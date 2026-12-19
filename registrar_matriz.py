"""Ejecuta la matriz con la API en memoria y guarda un registro nuevo."""

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path

from fastapi.testclient import TestClient
from matriz_pruebas import SCENARIOS, execute, fingerprint
from servicio.main import app


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True, help="Archivo JSON nuevo")
    args = parser.parse_args()
    # Solo se definen valores ficticios de configuración; no se accede a .env.
    os.environ["EXAMIA_MODE"] = "simulated"
    os.environ["EXAMIA_PROMPT_RELEASE"] = "docs/evidencias/gate2_prompt_01.json"
    with TestClient(app, raise_server_exceptions=False) as client:
        results = execute(client)
    report = {"timestamp_utc": datetime.now(timezone.utc).isoformat(), "mode": "simulated",
              "environment": "TestClient in-memory", "matrix_sha256": fingerprint(), "results": results}
    with args.output.open("x", encoding="utf-8") as output:
        json.dump(report, output, ensure_ascii=False, indent=2)
        output.write("\n")
    passed = sum(item["passed"] for item in results)
    print(f"Escenarios: {passed}/{len(SCENARIOS)}; evidencia: {args.output}")
    return 0 if passed == len(SCENARIOS) else 1


if __name__ == "__main__":
    raise SystemExit(main())
