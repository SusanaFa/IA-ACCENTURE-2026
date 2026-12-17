import pytest
from langgraph.types import Command
from src.prompt_registry import describe_version, diff_versions, latest_version
from src.prompt_review import build_review_graph
from src.rag_prompt import build_rag_prompt
from src.rag_pipeline import answer_question


def test_registry_tracks_real_prompt_and_different_fingerprints():
    previous = describe_version("v1")
    current = describe_version("v2")
    assert previous["sha256"] != current["sha256"]
    assert latest_version()["version"] == "v2"
    assert current["origin_commit"] == "30614c9"
    assert any(line.startswith("+") and "liberación" in line for line in diff_versions("v1", "v2"))
    prompt = build_rag_prompt().invoke({"question": "Consulta", "context": "Contexto"})
    assert prompt.to_messages()[0].content == current["text"]


@pytest.mark.parametrize("decision, expected", [(True, "approved"), (False, "rejected")])
def test_review_pauses_until_explicit_decision(decision, expected):
    graph = build_review_graph()
    config = {"configurable": {"thread_id": "test"}}
    paused = graph.invoke({"version": "v2"}, config)
    assert "__interrupt__" in paused
    assert "status" not in paused
    assert paused["__interrupt__"][0].value["sha256"] == describe_version("v2")["sha256"]
    result = graph.invoke(Command(resume=decision), config)
    assert result["status"] == expected


def test_review_rejects_non_boolean_decision():
    graph = build_review_graph()
    config = {"configurable": {"thread_id": "test"}}
    graph.invoke({"version": "v2"}, config)
    with pytest.raises(ValueError):
        graph.invoke(Command(resume="yes"), config)


@pytest.mark.parametrize("decision", [True, False])
def test_only_approved_review_creates_local_selection(tmp_path, decision):
    path = tmp_path / "selection.json"
    graph = build_review_graph()
    config = {"configurable": {"thread_id": "selection"}}
    graph.invoke({"version": "v1", "release_path": str(path)}, config)
    assert not path.exists()
    graph.invoke(Command(resume=decision), config)
    assert path.exists() is decision
    if decision:
        prompt = build_rag_prompt(str(path)).invoke({"question": "Consulta", "context": "Contexto"})
        assert prompt.to_messages()[0].content == describe_version("v1")["text"]


def test_modified_selection_is_rejected(tmp_path):
    path = tmp_path / "selection.json"
    path.write_text('{"version": "v2", "sha256": "alterada"}', encoding="utf-8")
    with pytest.raises(ValueError, match="huella"):
        build_rag_prompt(str(path))


def test_flow_refuses_missing_or_rejected_selection_before_retrieval(tmp_path):
    class NeverIndex:
        def similarity_search(self, question, k):
            pytest.fail("No debe recuperar documentos sin selección revisada")

    with pytest.raises(ValueError, match="selección"):
        answer_question(NeverIndex(), object(), "Consulta")
    missing = tmp_path / "rejected.json"
    graph = build_review_graph()
    config = {"configurable": {"thread_id": "rejected"}}
    graph.invoke({"version": "v2", "release_path": str(missing)}, config)
    graph.invoke(Command(resume=False), config)
    with pytest.raises(FileNotFoundError):
        answer_question(NeverIndex(), object(), "Consulta", release_path=str(missing))
