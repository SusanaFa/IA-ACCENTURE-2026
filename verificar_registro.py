"""Verifica consistencia de un registro ficticio sin leer archivos de credenciales."""

import argparse
import json
import re
import subprocess
from pathlib import Path

from escenarios import SCENARIOS
from verificar_ejecucion import validate_results

ROOT = Path(__file__).resolve().parent
RECORD = ROOT / "docs/registro_academico_41.md"
EVIDENCE = ROOT / "docs/evidencias/integral_commit_01.jsonl"
CODE_PATHS = ["src", "servicio", "interfaz", "tests", "config", "compose.yaml", "Dockerfile", "requirements.txt",
              "requirements-container.txt", "escenarios.py", "ejecutar_escenarios.py", "verificar_stack.py"]


def extract_section(text, title):
    match = re.search(rf"(?ms)^## {re.escape(title)}\s*\n(.*?)(?=^## |\Z)", text)
    return match.group(1).strip() if match else ""


def git_result(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)


def main():
    parser = argparse.ArgumentParser(description="Contraste adaptado de un registro de práctica.")
    parser.add_argument("--record", type=Path, default=RECORD)
    parser.add_argument("--evidence", type=Path, default=EVIDENCE)
    args = parser.parse_args()
    text = args.record.read_text(encoding="utf-8")
    sections = [extract_section(text, title) for title in ("Qué se observó", "Qué no se probó", "Siguiente paso")]
    structure = (text.count("<!-- AUTO:INICIO -->") == 1 and text.count("<!-- AUTO:FIN -->") == 1 and
                 text.index("<!-- AUTO:INICIO -->") < text.index("<!-- AUTO:FIN -->") and all(sections))
    completed = all(len(section) >= 30 and "[COMPLETAR" not in section for section in sections)
    commit = re.search(r"Código ejecutado:\s*`([0-9a-f]{7,40})`", text)
    exists = bool(commit) and git_result("cat-file", "-e", f"{commit.group(1)}^{{commit}}").returncode == 0
    changed = git_result("diff", "--name-only", commit.group(1), "--", *CODE_PATHS) if exists else None
    untracked = git_result("ls-files", "--others", "--exclude-standard", "--", *CODE_PATHS) if exists else None
    current = bool(exists and changed.returncode == 0 and not changed.stdout.strip() and
                   untracked.returncode == 0 and not untracked.stdout.strip())
    evidence = [json.loads(line) for line in args.evidence.read_text(encoding="utf-8").splitlines() if line.strip()]
    rows = re.findall(r"(?m)^\|\s*([EC]-\d+)\s*\|\s*(PASA|FALLA)\s*\|\s*(\d+)\s*\|$", text)
    expected_rows = {(row["id"], "PASA" if row["passed"] else "FALLA", str(row["actual_status"])) for row in evidence}
    count = re.search(r"Escenarios:\s*(\d+)/(\d+)", text)
    consistent = (validate_results(evidence, SCENARIOS) and len(rows) == len(expected_rows) and set(rows) == expected_rows and
                  bool(count) and (int(count[1]), int(count[2])) == (sum(row["passed"] for row in evidence), len(SCENARIOS)))
    description = sections[1].casefold()
    simulation = "simulad" in description and "gemini" in description and "no se probaron" in description
    checks = [("REG-1", structure, "marcas y secciones"),
              ("REG-2", completed, "secciones manuales escritas"),
              ("REG-3", current, "código vigente respecto al commit registrado"),
              ("REG-4", consistent, "resultados coherentes con la evidencia"),
              ("REG-5", simulation, "limitación del modo simulado declarada")]
    for name, passed, detail in checks:
        print(f"{'PASA' if passed else 'FALLA'} {name}: {detail}")
    print("NO EVALUADO REG-6: no se inspeccionan credenciales ni se garantiza ausencia de secretos")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
