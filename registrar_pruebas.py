"""Registra una ejecución HTTP; no sobrescribe evidencias anteriores."""

import argparse
from datetime import datetime, timezone
from pathlib import Path
import httpx2
from casos import CASES
from cliente_externo import run


def validate_coverage():
    valid = sum(case["id"].startswith("V-") for case in CASES)
    invalid = sum(case["id"].startswith("I-") for case in CASES)
    statuses = {case["status"] for case in CASES}
    if valid < 3 or invalid < 5 or not {404, 405, 422} <= statuses:
        raise ValueError("La tabla no cumple la cobertura mínima del curso")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True, help="Ruta nueva para conservar el registro")
    parser.add_argument("--base-url", default="http://127.0.0.1:8000")
    args = parser.parse_args()
    validate_coverage()
    try:
        results = run(args.base_url)
    except httpx2.RequestError:
        print("No se pudo conectar al servicio local; no se generó registro.")
        return 1
    with args.output.open("x", encoding="utf-8") as output:
        output.write(f"# Registro de pruebas HTTP\n\nFecha UTC: {datetime.now(timezone.utc).isoformat()}\n\n")
        output.write("| Caso | Descripción | Esperado | Obtenido | Resultado |\n| --- | --- | --- | --- | --- |\n")
        for case, passed, actual in results:
            output.write(f"| {case['id']} | {case['description']} | {case['status']} | {actual} | {'PASA' if passed else 'FALLA'} |\n")
    return 0 if all(passed for _, passed, _ in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
