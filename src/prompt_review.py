"""Pausa local para revisión humana de una versión de prompt."""

from typing import TypedDict
from pathlib import Path
import json
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import interrupt
from src.prompt_registry import describe_version


class ReviewState(TypedDict, total=False):
    version: str
    status: str
    release_path: str


def review_prompt(state: ReviewState):
    candidate = describe_version(state["version"])
    decision = interrupt({"version": candidate["version"], "sha256": candidate["sha256"],
                          "text": candidate["text"]})
    # Solo una decisión booleana explícita permite aprobar la revisión.
    if type(decision) is not bool:
        raise ValueError("La decisión humana debe ser True o False")
    if decision and state.get("release_path"):
        # Un archivo nuevo representa una selección local; no se sobrescriben evidencias.
        record = {"version": candidate["version"], "sha256": candidate["sha256"]}
        with Path(state["release_path"]).open("x", encoding="utf-8") as output:
            json.dump(record, output, ensure_ascii=False)
    return {"status": "approved" if decision else "rejected"}


def build_review_graph():
    builder = StateGraph(ReviewState)
    builder.add_node("review", review_prompt)
    builder.add_edge(START, "review")
    builder.add_edge("review", END)
    return builder.compile(checkpointer=InMemorySaver())
