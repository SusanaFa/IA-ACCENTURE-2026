"""Ensayo explícito del agente clásico con datos ficticios y API de Gemini."""

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path

from langchain_google_genai import ChatGoogleGenerativeAI

from src.exam_classic_agent import ask_classic_agent, build_classic_agent


def run_trial(agent):
    """Recoge observaciones reales sin determinar automáticamente su calidad."""
    turns = [
        ("period", "a", "¿Cuál es el primer y último día de febrero de 2024?"),
        ("rule", "b", "¿Cuál es la regla de firma para cobro y pago?"),
        ("memory_1", "c", "Para esta conversación ficticia, el centro se llama Centro Azul."),
        ("memory_2", "c", "¿Cómo se llama el centro que mencioné antes?"),
        ("isolation", "d", "¿Cómo se llama el centro que mencioné antes?"),
    ]
    records = []
    for case, session, question in turns:
        result = ask_classic_agent(agent, session, question)
        actions = [
            {"tool": action.tool, "arguments": action.tool_input, "observation": observation}
            for action, observation in result["intermediate_steps"]
        ]
        records.append({"timestamp": datetime.now(timezone.utc).isoformat(),
                        "case": case, "session_id": session, "input": question,
                        "actions": actions, "final_answer": result["output"]})
    return records


def main():
    parser = argparse.ArgumentParser(description="Consume API; utiliza únicamente datos ficticios.")
    parser.add_argument("--model", required=True, help="Nombre del modelo Gemini habilitado")
    parser.add_argument("--trace-file", required=True, type=Path, help="Archivo JSONL nuevo")
    args = parser.parse_args()
    if not (os.environ.get("GOOGLE_API_KEY") or os.environ.get("GEMINI_API_KEY")):
        parser.error("Configura la clave de Gemini en el entorno antes de ejecutar; no se lee .env.")
    # La creación exclusiva evita reemplazar evidencias de ejecuciones anteriores.
    with args.trace_file.open("x", encoding="utf-8") as output:
        records = run_trial(build_classic_agent(ChatGoogleGenerativeAI(model=args.model)))
        for record in records:
            output.write(json.dumps(record, ensure_ascii=False) + "\n")
    print(f"Ensayo terminado. Revisa manualmente la traza: {args.trace_file}")


if __name__ == "__main__":
    main()
