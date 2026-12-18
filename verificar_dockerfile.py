"""Comprobación estática orientativa de los archivos del bloque 37."""

import re
from pathlib import Path


def check(dockerfile=Path("Dockerfile"), dockerignore=Path(".dockerignore")):
    content = dockerfile.read_text(encoding="utf-8")
    ignore = dockerignore.read_text(encoding="utf-8").splitlines()
    lines = [line.strip() for line in content.splitlines() if line.strip() and not line.lstrip().startswith("#")]
    base = next((line for line in lines if line.upper().startswith("FROM ")), "")
    install = next((i for i, line in enumerate(lines) if line.upper().startswith("RUN ") and "pip install" in line), -1)
    code_copy = next((i for i, line in enumerate(lines) if line.upper().startswith("COPY ") and "servicio" in line), -1)
    user = next((line.split(maxsplit=1)[1] for line in reversed(lines) if line.upper().startswith("USER ")), "")
    env_lines = "\n".join(line for line in lines if line.upper().startswith(("ENV ", "ARG ")))
    return [
        ("DF-1", bool(re.match(r"^FROM\s+[^\s:]+:(?!latest\b)[^\s]+", base, re.I)), "Imagen base con etiqueta"),
        ("DF-2", install >= 0 and code_copy > install, "Instalación antes del código"),
        ("DF-3", "0.0.0.0" in content, "Escucha para acceso desde el contenedor"),
        ("DF-4", bool(user) and user not in {"root", "0"}, "Usuario final no root"),
        ("DF-5", not re.search(r"\b(?:api[_-]?key|secret|password|token)\b", env_lines, re.I), "Sin nombres de secreto en ENV o ARG"),
        ("DF-6", {".git", ".env", ".env.*", "venv", ".venv", "docs/evidencias"} <= set(ignore), "Exclusiones básicas presentes"),
        ("DF-7", any(line.upper().startswith("HEALTHCHECK ") for line in lines), "Comprobación de salud declarada"),
    ]


def main():
    results = check()
    for code, passed, explanation in results:
        print(f"{'PASA' if passed else 'FALLA'} {code}: {explanation}")
    return 0 if all(passed for _, passed, _ in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
