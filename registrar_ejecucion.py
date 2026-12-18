"""Registra evidencia existente sin inventar resultados ni sobrescribir archivos."""

import argparse
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from escenarios import SCENARIOS


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--evidence", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    records = [json.loads(line) for line in args.evidence.read_text(encoding="utf-8").splitlines() if line.strip()]
    ids = [record.get("id") for record in records]
    if len(ids) != len(set(ids)) or set(ids) != {scenario["id"] for scenario in SCENARIOS}:
        raise ValueError("La evidencia no coincide con la tabla de escenarios")
    if any(type(record.get("passed")) is not bool for record in records):
        raise ValueError("Resultado de escenario inválido")
    revision = subprocess.run(["git", "rev-parse", "--short", "HEAD"], check=True, capture_output=True, text=True).stdout.strip()
    status = subprocess.run(["git", "status", "--porcelain", "--", "servicio", "interfaz", "src", "compose.yaml", "Dockerfile", "escenarios.py"],
                            check=True, capture_output=True, text=True).stdout
    passed = sum(record["passed"] for record in records)
    with args.output.open("x", encoding="utf-8") as output:
        output.write("# Registro de ejecución integral\n\n")
        output.write(f"Fecha UTC: {datetime.now(timezone.utc).isoformat()}\n\nCommit previo: `{revision}`. ")
        output.write("Hay cambios de código sin confirmar.\n\n" if status else "Sin cambios detectados en las rutas de código revisadas.\n\n")
        output.write(f"Escenarios: {passed}/{len(records)}. Evidencia: `{args.evidence.as_posix()}`.\n\n")
        output.write("Componentes: interfaz, red y API locales; recuperación y modelo simulados; corpus ficticio.\n\n")
        output.write("No se probaron Gemini, conciliación financiera ni datos reales. La cifra no acredita respaldo semántico general.\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
