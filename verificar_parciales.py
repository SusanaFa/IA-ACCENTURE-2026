"""Autochequeo adaptado del plan parcial; no reemplaza el verificador del curso."""

import ast
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PLAN = ROOT / "docs/pruebas_parciales.md"
FORBIDDEN_IMPORTS = {"requests", "httpx", "httpx2", "subprocess", "socket", "docker"}


def load_components():
    rows = []
    for line in PLAN.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        columns = [column.strip() for column in line.strip().strip("|").split("|")]
        if len(columns) != 7 or not columns[4].startswith("`tests/parciales/"):
            continue
        rows.append((columns[0], columns[4].strip("`"), columns[6]))
    return rows


def analyze_test(path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    tests = [node for node in tree.body if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
             and node.name.startswith("test_")]
    forbidden = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            forbidden.extend(alias.name for alias in node.names if alias.name.split(".")[0] in FORBIDDEN_IMPORTS)
        elif isinstance(node, ast.ImportFrom) and (node.module or "").split(".")[0] in FORBIDDEN_IMPORTS:
            forbidden.append(node.module)
        elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "os" and node.attr in {"environ", "getenv"}:
            forbidden.append("acceso directo al entorno")
    return tests, forbidden


def main():
    components = load_components()
    files = [ROOT / relative for _, relative, _ in components]
    present = len(components) >= 4 and all(path.is_file() for path in files)
    checks = [("PAR-1", present, f"{len(components)} componentes declarados")]
    if not present:
        print("FALLA PAR-1: faltan componentes o archivos")
        return 1
    analysis = [analyze_test(path) for path in files]
    contracts = all(len(tests) >= 3 and any(test.name.startswith("test_contrato") for test in tests)
                    for tests, _ in analysis)
    checks.append(("PAR-2", contracts, "mínimo tres pruebas y un contrato por archivo"))
    isolated = all(not forbidden for _, forbidden in analysis)
    checks.append(("PAR-3", isolated, "sin imports de red, procesos ni acceso directo al entorno detectados"))
    results = [subprocess.run([sys.executable, "-m", "pytest", str(path), "-q", "-p", "no:cacheprovider"],
                              cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode for path in files]
    checks.append(("PAR-4", all(code == 0 for code in results), "ejecución aislada de cada archivo"))
    detected = all(re.fullmatch(r"s[ií]", decision, re.I) for _, _, decision in components)
    checks.append(("PAR-5", detected, "defectos del plan marcados como detectados"))
    for name, passed, detail in checks:
        print(f"{'PASA' if passed else 'FALLA'} {name}: {detail}")
    print("El análisis estático es limitado y no demuestra que toda la solución esté cubierta.")
    return 0 if all(passed for _, passed, _ in checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
