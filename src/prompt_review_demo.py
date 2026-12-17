"""Demostración interactiva local; no cambia el prompt activo ni despliega."""

from uuid import uuid4
from langgraph.types import Command
from src.prompt_review import build_review_graph


def main():
    graph = build_review_graph()
    config = {"configurable": {"thread_id": uuid4().hex}}
    paused = graph.invoke({"version": "v2"}, config)
    candidate = paused["__interrupt__"][0].value
    print(f"Versión: {candidate['version']}\nSHA-256: {candidate['sha256']}")
    print(candidate["text"])
    decision = input("Escribe APROBAR para aprobar esta revisión; cualquier otra respuesta la rechaza: ")
    result = graph.invoke(Command(resume=decision.strip() == "APROBAR"), config)
    print(f"Resultado de revisión: {result['status']}. No se desplegó ni activó ninguna versión.")


if __name__ == "__main__":
    main()
