"""Autochequeo local del Gate 2; no sustituye la evaluación académica."""

import io
import logging

import pytest
from langchain_core.embeddings import Embeddings
from langchain_core.messages import AIMessage
from langgraph.types import Command

from src.prompt_review import build_review_graph
from src.rag_index import create_index, open_index
from src.rag_observability import configure_logging
from src.rag_pipeline import answer_question


class ExampleEmbeddings(Embeddings):
    def embed_documents(self, texts):
        return [self.embed_query(text) for text in texts]

    def embed_query(self, text):
        return [1.0, 0.0]


class ExampleModel:
    def invoke(self, prompt):
        return AIMessage(content="Información ficticia [ejemplo.txt]",
                         usage_metadata={"input_tokens": 12, "output_tokens": 5, "total_tokens": 17})


@pytest.fixture
def local_service(tmp_path):
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "ejemplo.txt").write_text("Contenido ficticio de consulta.", encoding="utf-8")
    path = tmp_path / "index"
    create_index(corpus, path, ExampleEmbeddings())
    return open_index(path, ExampleEmbeddings(), corpus_dir=corpus), ExampleModel()


def test_pipeline_runs_with_persisted_index(local_service, reviewed_prompt):
    index, model = local_service
    result = answer_question(index, model, "Consulta ficticia", release_path=reviewed_prompt)
    assert result["answer"]
    assert result["sources"] == ["ejemplo.txt"]


def test_response_cites_retrieved_source_in_simulated_case(local_service, reviewed_prompt):
    index, model = local_service
    result = answer_question(index, model, "Consulta ficticia", release_path=reviewed_prompt)
    assert any(source in result["answer"] for source in result["sources"])


def test_logs_do_not_contain_fictitious_sensitive_input(local_service, reviewed_prompt):
    index, model = local_service
    stream = io.StringIO()
    handler = configure_logging(stream)
    question = "Consulta ficticia de ana.perez@example.com"
    try:
        answer_question(index, model, question, release_path=reviewed_prompt)
        logs = stream.getvalue()
        assert '"event": "completed"' in logs
        assert "ana.perez@example.com" not in logs
        assert question not in logs
        assert "Contenido ficticio de consulta" not in logs
    finally:
        logging.getLogger("examia.rag").removeHandler(handler)
        handler.close()


def test_review_graph_pauses_and_resumes_with_approval(tmp_path):
    graph = build_review_graph()
    config = {"configurable": {"thread_id": "gate2-test"}}
    selected = tmp_path / "selection.json"
    paused = graph.invoke({"version": "v2", "release_path": str(selected)}, config)
    assert "__interrupt__" in paused
    assert not selected.exists()
    final = graph.invoke(Command(resume=True), config)
    assert final["status"] == "approved"
    assert selected.exists()
