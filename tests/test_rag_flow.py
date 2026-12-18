from langchain_core.embeddings import Embeddings
from langchain_core.messages import AIMessage
import pytest

from src.rag_index import create_index, open_index, update_index
from src.rag_evaluation import retrieval_metrics
from src.rag_pipeline import answer_question, estimate_generation_cost
from src.rag_corpus import load_corpus, split_corpus
from src.rag_trial import CASES
from pathlib import Path


class FakeEmbeddings(Embeddings):
    def embed_documents(self, texts):
        return [self.embed_query(text) for text in texts]

    def embed_query(self, text):
        return [float("firma" in text.lower()), float("mes" in text.lower()), 1.0]


class FakeModel:
    def invoke(self, prompt):
        assert "Fuente:" in prompt.to_string()
        return AIMessage(content="Respuesta simulada [02_firma.txt]", usage_metadata={"input_tokens": 100, "output_tokens": 20, "total_tokens": 120})


def test_index_persists_and_reopens_without_overwriting(tmp_path):
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "firma.txt").write_text("La firma es necesaria.", encoding="utf-8")
    index_path = tmp_path / "index"
    create_index(corpus, index_path, FakeEmbeddings())
    reopened = open_index(index_path, FakeEmbeddings(), corpus_dir=corpus)
    assert reopened.similarity_search("firma", k=1)[0].metadata["source"] == "firma.txt"
    with pytest.raises(FileExistsError):
        create_index(corpus, index_path, FakeEmbeddings())
    (corpus / "firma.txt").write_text("La fuente ha cambiado.", encoding="utf-8")
    with pytest.raises(ValueError, match="no coincide"):
        open_index(index_path, FakeEmbeddings(), corpus_dir=corpus)


def test_incremental_index_synchronizes_and_avoids_reembedding_unchanged(tmp_path):
    class CountingEmbeddings(FakeEmbeddings):
        def __init__(self):
            self.calls = []

        def embed_documents(self, texts):
            self.calls.extend(texts)
            return super().embed_documents(texts)

    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "keep.txt").write_text("Se conserva.", encoding="utf-8")
    (corpus / "change.txt").write_text("Versión anterior.", encoding="utf-8")
    (corpus / "remove.txt").write_text("Se elimina del corpus.", encoding="utf-8")
    index_path = tmp_path / "index"
    embeddings = CountingEmbeddings()
    create_index(corpus, index_path, embeddings)
    embeddings.calls.clear()
    (corpus / "change.txt").write_text("Versión actualizada.", encoding="utf-8")
    (corpus / "remove.txt").unlink()
    (corpus / "new.txt").write_text("Documento nuevo.", encoding="utf-8")
    assert update_index(corpus, index_path, embeddings) == {"updated": 2, "removed": 1, "unchanged": 1}
    assert sorted(embeddings.calls) == ["Documento nuevo.", "Versión actualizada."]
    index = open_index(index_path, embeddings, corpus_dir=corpus)
    items = index._collection.get(include=["documents"])
    assert dict(zip(items["ids"], items["documents"])) == {
        "keep.txt:0": "Se conserva.", "change.txt:0": "Versión actualizada.", "new.txt:0": "Documento nuevo."}
    embeddings.calls.clear()
    assert update_index(corpus, index_path, embeddings) == {"updated": 0, "removed": 0, "unchanged": 3}
    assert embeddings.calls == []


def test_interrupted_index_update_blocks_open_and_can_be_retried(tmp_path):
    class BrokenEmbeddings(FakeEmbeddings):
        def embed_documents(self, texts):
            raise RuntimeError("fallo simulado")

    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "sample.txt").write_text("Original.", encoding="utf-8")
    index_path = tmp_path / "index"
    create_index(corpus, index_path, FakeEmbeddings())
    (corpus / "sample.txt").write_text("Modificado.", encoding="utf-8")
    with pytest.raises(RuntimeError, match="fallo simulado"):
        update_index(corpus, index_path, BrokenEmbeddings())
    with pytest.raises(ValueError, match="incompleta"):
        open_index(index_path, FakeEmbeddings())
    assert update_index(corpus, index_path, FakeEmbeddings())["updated"] == 1
    assert open_index(index_path, FakeEmbeddings(), corpus_dir=corpus).similarity_search("consulta", k=1)[0].page_content == "Modificado."


def test_pipeline_measures_and_estimates_without_guessing_cost(tmp_path, reviewed_prompt):
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "02_firma.txt").write_text("La firma es necesaria.", encoding="utf-8")
    index = create_index(corpus, tmp_path / "index", FakeEmbeddings())
    result = answer_question(index, FakeModel(), "firma", k=1, release_path=reviewed_prompt)
    assert result["sources"] == ["02_firma.txt"]
    assert result["total_seconds"] >= result["retrieval_seconds"]
    assert estimate_generation_cost(result["usage"], 1, 2) == pytest.approx(0.00014)
    assert estimate_generation_cost(None, 1, 2) is None


def test_release_guard_preserves_model_answer_and_states_confirmed_rule(tmp_path, reviewed_prompt):
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "02_firma.txt").write_text("Firma y liberación.", encoding="utf-8")
    index = create_index(corpus, tmp_path / "index", FakeEmbeddings())
    result = answer_question(index, FakeModel(), "¿Hay que esperar la liberación?", k=1, release_path=reviewed_prompt)
    assert result["guard_applied"] is True
    assert result["model_answer"] == "Respuesta simulada [02_firma.txt]"
    assert "orden entre firma y liberación" in result["answer"]
    assert "cobrar al centro y pagar al médico" in result["answer"]


def test_release_guard_requests_review_when_rule_is_not_retrieved(tmp_path, reviewed_prompt):
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "otra.txt").write_text("Información no relacionada.", encoding="utf-8")
    index = create_index(corpus, tmp_path / "index", FakeEmbeddings())
    result = answer_question(index, FakeModel(), "¿Hay que esperar la liberacion?", k=1, release_path=reviewed_prompt)
    assert result["guard_applied"] is True
    assert "revisión humana" in result["answer"]
    assert "Respuesta simulada" in result["model_answer"]


@pytest.mark.parametrize("response", [
    "Una respuesta sin fuente.",
    "Una respuesta [inventada.txt].",
    "Una respuesta [02_firma.txt] y [inventada.txt].",
    "Una respuesta [02_firma.txt] y [otra/inventada.txt].",
    "Una respuesta [02_firma.txt.maliciosa].",
])
def test_invalid_citations_require_review(tmp_path, reviewed_prompt, response):
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "02_firma.txt").write_text("La firma es necesaria.", encoding="utf-8")
    index = create_index(corpus, tmp_path / "index", FakeEmbeddings())
    events = []

    class Model:
        def invoke(self, prompt):
            return AIMessage(content=response)

    result = answer_question(index, Model(), "firma", k=1, release_path=reviewed_prompt, event_sink=events.append)
    assert "revisión humana" in result["answer"]
    assert result["model_answer"] is None
    assert any(event.get("reason") == "invalid_citations" for event in events)


def test_metrics_count_unique_sources_and_require_relevance():
    assert retrieval_metrics(["a", "a", "b"], ["a", "c"]) == {
        "precision": 0.5, "recall": 0.5, "retrieved": ["a", "b"], "relevant": ["a", "c"]}
    assert retrieval_metrics([], ["a"])["recall"] == 0
    with pytest.raises(ValueError):
        retrieval_metrics(["a"], [])


def test_evaluation_labels_refer_to_actual_chunk_ids():
    chunks = split_corpus(load_corpus(Path("docs/rag_corpus")))
    known_ids = {chunk.metadata["chunk_id"] for chunk in chunks}
    assert 8 <= len(CASES) <= 15
    assert all(set(relevant) <= known_ids for _, relevant in CASES)
