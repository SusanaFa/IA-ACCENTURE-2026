"""Comprobación documental limitada; no lee credenciales ni ejecuta Docker."""

import re
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent
SECTIONS = ("Requisitos", "Variables de entorno", "Cómo arrancar", "Cómo comprobar que funciona",
            "Cómo detener", "Pruebas automatizadas", "Problemas frecuentes", "Decisiones técnicas",
            "Estructura del repositorio", "Limitaciones conocidas")


def local_links(text):
    return [target.split("#", 1)[0] for target in re.findall(r"\]\(([^)]+)\)", text)
            if not target.startswith(("http:", "https:", "#", "mailto:"))]


def main():
    text = (ROOT / "README.md").read_text(encoding="utf-8-sig")
    compose = yaml.safe_load((ROOT / "compose.yaml").read_text(encoding="utf-8"))
    dockerfile = (ROOT / "Dockerfile").read_text(encoding="utf-8")
    sections = all(re.search(rf"(?m)^##\s+{re.escape(section)}\s*$", text) for section in SECTIONS)
    paths = local_links(text)
    links = bool(paths) and all((ROOT / path).is_file() for path in paths)
    services = compose.get("services", {})
    variables = {key for service in services.values() for key in service.get("environment", {})}
    variable_docs = all(variable in text for variable in variables)
    ports = {str(value).split(":")[-2] for service in services.values() for value in service.get("ports", [])}
    port_docs = all(port in text for port in ports)
    base = re.search(r"(?m)^FROM\s+python:(\d+\.\d+)", dockerfile)
    python_version = bool(base) and f"Python {base.group(1)}" in text.replace("**", "")
    commands = all(command in text for command in ("docker compose", "python -m pytest", "uvicorn", "config/compose.defaults"))
    checks = [("README-1", sections, "secciones principales"), ("README-2", links, "enlaces locales"),
              ("README-3", variable_docs, "variables de composición"), ("README-4", port_docs, "puertos de composición"),
              ("README-5", python_version, "versión de Python de la imagen"), ("README-6", commands, "comandos básicos")]
    for name, passed, detail in checks:
        print(f"{'PASA' if passed else 'FALLA'} {name}: {detail}")
    print("NO EVALUADO: secretos, ejecución desde clon y claridad para una persona.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
