"""Genera ejemplos ficticios ejecutando la API en memoria, sin red ni Gemini."""

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path

from fastapi.testclient import TestClient
from servicio.main import app

EXAMPLES = [
    ("GET", "/health", None),
    ("GET", "/rules/signature", None),
    ("GET", "/rules/unknown", None),
    ("GET", "/periods/2024/2", None),
    ("POST", "/queries", {"question": "¿Qué exige la firma?"}),
    ("POST", "/queries", {"question": ""}),
]


def generate(output_path):
    # Son variables de práctica; no se lee ni se muestra ninguna credencial.
    os.environ["EXAMIA_MODE"] = "simulated"
    os.environ["EXAMIA_PROMPT_RELEASE"] = "docs/evidencias/gate2_prompt_01.json"
    with TestClient(app, raise_server_exceptions=False) as client:
        blocks = []
        for method, path, payload in EXAMPLES:
            response = client.request(method, path, **({"json": payload} if payload is not None else {}))
            body = response.json()
            if isinstance(body, dict) and "trace_id" in body:
                body["trace_id"] = "<identificador variable>"
            blocks.append((method, path, payload, response.status_code, body))
    with Path(output_path).open("x", encoding="utf-8") as output:
        output.write("# Ejemplos de la API de Examia\n\n")
        output.write(f"Generado en UTC: {datetime.now(timezone.utc).isoformat()}. ")
        output.write("Ejecutados con TestClient en memoria, datos ficticios y modo simulado; no se llamó a Gemini. ")
        output.write("Son una fotografía de la ejecución, no una garantía de comportamiento futuro.\n\n")
        for method, path, payload, status, body in blocks:
            output.write(f"## {method} {path}\n\n")
            if payload is not None:
                output.write("Petición:\n\n```json\n" + json.dumps(payload, ensure_ascii=False, indent=2) + "\n```\n\n")
            output.write(f"Respuesta HTTP {status}:\n\n```json\n" + json.dumps(body, ensure_ascii=False, indent=2) + "\n```\n\n")
        output.write("`GET /rules/{topic}` acepta `signature`, `monthly_assignment` y `rejected_exam`. ")
        output.write("Los errores no reproducen deliberadamente el cuerpo recibido. La API local no tiene autenticación.\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True, help="Archivo nuevo; no sobrescribe evidencia")
    args = parser.parse_args()
    generate(args.output)
    print(f"Ejemplos guardados en {args.output}")


if __name__ == "__main__":
    main()
