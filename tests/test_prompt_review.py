import pytest
from langgraph.types import Command
from src.prompt_registry import describe_version
from src.prompt_review import build_review_graph
from src.rag_prompt import build_rag_prompt


def test_registry_tracks_real_prompt_and_different_fingerprints():
    previous = describe_version("v1")
    current = describe_version("v2")
    assert previous["sha256"] != current["sha256"]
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
