"""Prueba defectos en copias temporales; nunca modifica el código del proyecto."""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


MUTATIONS = [
    ("recuperación", "servicio/practice.py", "self.chunks = split_corpus(load_corpus(corpus_dir))",
     "self.chunks = split_corpus(load_corpus(corpus_dir))\n        for chunk in self.chunks: chunk.metadata.pop('source', None)",
     "tests/parciales/test_practice_index.py"),
    ("modelo", "servicio/practice.py", "[{match.group(1)}]", "[sin_fuente]",
     "tests/parciales/test_practice_model.py"),
    ("modo", "servicio/logic.py", 'if mode == "simulated":', 'if mode == "simulato":',
     "tests/parciales/test_practice_mode.py"),
    ("periodo", "servicio/logic.py", 'return get_monthly_period.invoke({"year": year, "month": month})',
     'return "2024-02-01 a 2024-02-28"', "tests/parciales/test_practice_rules.py"),
]


def main():
    root = Path(__file__).resolve().parent
    outcomes = []
    for name, file_path, before, after, test_path in MUTATIONS:
        with tempfile.TemporaryDirectory(prefix="examia-defect-") as folder:
            workspace = Path(folder)
            for directory in ("src", "servicio", "tests/parciales", "docs/rag_corpus"):
                shutil.copytree(root / directory, workspace / directory, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            shutil.copy2(root / "tests/conftest.py", workspace / "tests/conftest.py")
            target = workspace / file_path
            content = target.read_text(encoding="utf-8")
            if content.count(before) != 1:
                print(f"NO EVALUADO {name}: no se encontró un punto de cambio único")
                outcomes.append(False)
                continue
            target.write_text(content.replace(before, after, 1), encoding="utf-8")
            result = subprocess.run([sys.executable, "-m", "pytest", test_path, "-q", "-p", "no:cacheprovider"],
                                    cwd=workspace, capture_output=True, text=True)
            # pytest usa 1 para fallos de pruebas; otros códigos no prueban detección.
            detected = result.returncode == 1
            outcomes.append(detected)
            print(f"{'DETECTADO' if detected else 'NO EVALUADO O NO DETECTADO'} {name} (código {result.returncode})")
    return 0 if all(outcomes) else 1


if __name__ == "__main__":
    raise SystemExit(main())
