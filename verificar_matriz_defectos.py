"""Introduce dos defectos solo en copias temporales y verifica su detección."""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MUTATIONS = [
    ("MP-06", "max_length=500", "max_length=501"),
    ("MP-05", "return value.strip() if isinstance(value, str) else value", "return value"),
]


def main():
    detected = []
    for case_id, before, after in MUTATIONS:
        with tempfile.TemporaryDirectory(prefix="examia-matrix-defect-") as directory:
            root = Path(directory)
            for folder in ("src", "servicio", "docs/rag_corpus"):
                shutil.copytree(ROOT / folder, root / folder, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            (root / "tests").mkdir()
            for name in ("conftest.py", "test_matriz_pruebas.py"):
                shutil.copy2(ROOT / "tests" / name, root / "tests" / name)
            for name in ("matriz_pruebas.py", "verificar_matriz.py"):
                shutil.copy2(ROOT / name, root / name)
            schema = root / "servicio/schemas.py"
            text = schema.read_text(encoding="utf-8")
            if text.count(before) != 1:
                print(f"NO EVALUADO {case_id}: punto de cambio no identificado")
                detected.append(False)
                continue
            schema.write_text(text.replace(before, after, 1), encoding="utf-8")
            result = subprocess.run([sys.executable, "-m", "pytest", "tests/test_matriz_pruebas.py", "-q",
                                     "-p", "no:cacheprovider"], cwd=root, capture_output=True, text=True)
            saw_failure = (result.returncode == 1 and "test_matrix_against_application_with_simulated_model" in result.stdout
                           and case_id in result.stdout)
            detected.append(saw_failure)
            print(f"{'DETECTADO' if saw_failure else 'NO EVALUADO O NO DETECTADO'} {case_id}")
    return 0 if all(detected) else 1


if __name__ == "__main__":
    raise SystemExit(main())
