from langchain_core.embeddings import Embeddings
from langchain_core.messages import AIMessage
import pytest

from src.rag_index import create_index, open_index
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
