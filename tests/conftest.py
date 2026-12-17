import pytest
from langgraph.types import Command
from src.prompt_review import build_review_graph


@pytest.fixture
def reviewed_prompt(tmp_path):
    path = tmp_path / "approved-prompt.json"
    graph = build_review_graph()
    config = {"configurable": {"thread_id": "fixture"}}
    graph.invoke({"version": "v2", "release_path": str(path)}, config)
    graph.invoke(Command(resume=True), config)
    return str(path)
