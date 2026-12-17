"""Demostración local con respuestas programadas y datos ficticios."""

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

from langchain_core.language_models.fake_chat_models import FakeMessagesListChatModel
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage

from src.exam_agent import ask_exam_agent, build_exam_agent


class DemoModel(FakeMessagesListChatModel):
    def bind_tools(self, tools, **kwargs):
        # El modelo de demostración devuelve llamadas ya programadas.
        return self


def run_demo():
    """Devuelve el historial ficticio; no consulta ningún servicio externo."""
    model = DemoModel(responses=[
        AIMessage(content="", tool_calls=[{
            "name": "get_monthly_period",
            "args": {"year": 2024, "month": 2},
            "id": "demo-period",
        }]),
        AIMessage(content="El período es del 1 al 29 de febrero de 2024."),
        AIMessage(content="", tool_calls=[{
            "name": "get_exam_rule",
            "args": {"topic": "monthly_assignment"},
            "id": "demo-rule",
        }]),
        AIMessage(content="La fecha de imputación está pendiente de confirmación humana."),
    ])
    agent = build_exam_agent(model)
    ask_exam_agent(agent, "demo", "¿Cuál es el período de febrero de 2024?")
    return ask_exam_agent(agent, "demo", "¿Cómo se decide la imputación?")["messages"]


def demo_traces(messages):
    """Construye trazas del ejemplo ficticio para revisión manual."""
    traces = []
    calls = {}
    for message in messages:
        if isinstance(message, HumanMessage):
            traces.append({"timestamp": datetime.now(timezone.utc).isoformat(),
                           "session_id": "demo", "input": message.content,
                           "actions": [], "final_answer": ""})
        elif isinstance(message, AIMessage):
            for call in message.tool_calls:
                action = {"tool": call["name"], "arguments": call["args"], "observation": None}
                traces[-1]["actions"].append(action)
                calls[call["id"]] = action
            if message.content:
                traces[-1]["final_answer"] = message.content
        elif isinstance(message, ToolMessage):
            calls[message.tool_call_id]["observation"] = message.content
    return traces


def main():
    parser = argparse.ArgumentParser(description="Demostración local; solo datos ficticios.")
    parser.add_argument("--trace-file", type=Path, help="Archivo nuevo JSONL para el ejemplo ficticio")
    args = parser.parse_args()
    print("Demostración con respuestas programadas y datos ficticios")
    messages = run_demo()
    for message in messages:
        if isinstance(message, HumanMessage):
            print(f"Usuario: {message.content}")
        elif isinstance(message, ToolMessage):
            print(f"Resultado ({message.name}): {message.content}")
        elif isinstance(message, AIMessage):
            for call in message.tool_calls:
                print(f"Herramienta: {call['name']} {call['args']}")
            if message.content:
                print(f"Asistente: {message.content}")
    if args.trace_file:
        # El modo exclusivo evita sobrescribir evidencias existentes.
        with args.trace_file.open("x", encoding="utf-8") as output:
            for trace in demo_traces(messages):
                output.write(json.dumps(trace, ensure_ascii=False) + "\n")
        print(f"Traza ficticia guardada en {args.trace_file}")


if __name__ == "__main__":
    main()
