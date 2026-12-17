"""Prototipo local de agente; el modelo se proporciona desde fuera."""

from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from src.exam_tools import get_exam_rule, get_monthly_period


def build_exam_agent(model):
    # La memoria vive únicamente en este proceso y separa los identificadores.
    return create_agent(
        model=model,
        tools=[get_exam_rule, get_monthly_period],
        checkpointer=InMemorySaver(),
        system_prompt=(
            "Eres Examia. Usa las herramientas para consultar reglas y períodos. "
            "Indica que la imputación mensual y los exámenes rechazados "
            "requieren definición humana. No autorices cobros ni pagos, "
            "no inventes reglas ni afirmes haber ejecutado acciones reales."
        ),
    )


def ask_exam_agent(agent, session_id: str, message: str):
    """Ejecuta un turno y devuelve el historial de la sesión para revisión."""
    if not session_id.strip() or not message.strip():
        raise ValueError("La sesión y el mensaje no pueden estar vacíos")
    return agent.invoke(
        {"messages": [{"role": "user", "content": message}]},
        config={"configurable": {"thread_id": session_id}},
    )
