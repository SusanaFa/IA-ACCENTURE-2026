"""Contrasta la estructura de riesgos y, opcionalmente, ejecuta sondas ficticias."""

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EVIDENCE_TESTS = ["tests/test_risk_probes.py", "tests/test_grounding_review.py",
                  "tests/test_rag_observability.py", "tests/test_prompt_review.py"]


def risk_ids(text):
    return re.findall(r"(?m)^\|\s*(R-\d+)\s*\|", text)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-evidence", action="store_true", help="Ejecuta sondas ficticias locales")
    args = parser.parse_args()
    matrix = (ROOT / "docs/matriz_riesgos_verificada.md").read_text(encoding="utf-8")
    identifiers = risk_ids(matrix)
    structure = len(identifiers) >= 5 and len(identifiers) == len(set(identifiers))
    files = all((ROOT / path).is_file() for path in EVIDENCE_TESTS)
    print(f"{'PASA' if structure else 'FALLA'} RIE-1: riesgos con identificadores únicos")
    print(f"{'PASA' if files else 'FALLA'} RIE-2: archivos de sondas disponibles")
    print("NO EVALUADO RIE-3: puntajes residuales y aceptación requieren revisión humana")
    if args.run_evidence and files:
        result = subprocess.run([sys.executable, "-m", "pytest", *EVIDENCE_TESTS, "-q", "-p", "no:cacheprovider"], cwd=ROOT)
        print(f"{'PASA' if result.returncode == 0 else 'FALLA'} RIE-4: sondas de práctica")
    else:
        print("NO EVALUADO RIE-4: sondas no ejecutadas en esta revisión")
    print("NO EVALUADO RIE-5: inspección completa de secretos y condiciones de producción")
    print("No se asigna una aprobación total mientras haya comprobaciones pendientes.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
