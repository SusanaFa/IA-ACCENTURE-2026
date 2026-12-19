"""Verifica forma y vigencia de la matriz; no evalúa su calidad semántica."""

import argparse
import json
from pathlib import Path
from matriz_pruebas import SCENARIOS, fingerprint


def check_structure(scenarios):
    ids = [item.get("id") for item in scenarios]
    kinds = {item.get("kind") for item in scenarios}
    fields = {"id", "kind", "method", "path", "status", "contains", "requirements"}
    return (len(ids) >= 4 and len(ids) == len(set(ids)) and
            {"valid", "invalid", "boundary"} <= kinds and
            all(fields <= item.keys() and item["requirements"] for item in scenarios))


def check_evidence(report, scenarios=SCENARIOS):
    expected = {item["id"]: item["status"] for item in scenarios}
    rows = report.get("results", [])
    ids = [row.get("id") for row in rows]
    return (report.get("matrix_sha256") == fingerprint(scenarios) and
            report.get("mode") == "simulated" and len(ids) == len(set(ids)) and set(ids) == set(expected) and
            all(row.get("passed") is True and row.get("actual_status") == expected[row["id"]] for row in rows))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--evidence", type=Path, required=True)
    args = parser.parse_args()
    structure = check_structure(SCENARIOS)
    print(f"{'PASA' if structure else 'FALLA'}: estructura de matriz")
    if not args.evidence.is_file():
        print("NO EVALUADO: falta el registro de ejecución")
        return 1
    report = json.loads(args.evidence.read_text(encoding="utf-8"))
    valid = check_evidence(report)
    print(f"{'PASA' if valid else 'FALLA'}: huella y resultados del registro")
    print("RF-05 (contenedor) requiere comprobación separada; la matriz no cubre decisiones financieras reales.")
    return 0 if structure and valid else 1


if __name__ == "__main__":
    raise SystemExit(main())
