"""Autochequeo adaptado del bloque 38 sin leer archivos de credenciales."""

import re
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent
HEADINGS = ("Requisitos", "Variables de entorno", "Cómo arrancar", "Cómo comprobar que funciona", "Cómo detener", "Problemas frecuentes")


def main():
    readme = (ROOT / "README.md").read_text(encoding="utf-8-sig")
    review = (ROOT / "docs/verificacion_cruzada.md").read_text(encoding="utf-8")
    compose = yaml.safe_load((ROOT / "compose.yaml").read_text(encoding="utf-8"))
    services = compose.get("services", {})
    composition = len(services) >= 2 and any(service.get("depends_on") for service in services.values())
    composition = composition and all(service.get("image") and not service["image"].endswith(":latest") for service in services.values())
    headings = all(re.search(rf"(?m)^##\s+{re.escape(heading)}\s*$", readme) for heading in HEADINGS)
    variables = {key for service in services.values() for key in service.get("environment", {})}
    documented = all(name in readme for name in variables)
    links = re.findall(r"\]\(([^)]+)\)", readme)
    paths = [target.split("#", 1)[0] for target in links if not target.startswith(("http:", "https:", "#", "mailto:"))]
    existing = all((ROOT / path).exists() for path in paths)
    ports = {str(item).split(":")[-2] for service in services.values() for item in service.get("ports", [])}
    port_docs = all(port in readme for port in ports)
    results = re.findall(r"(?m)^-\s*(VC-[1-6])[^\n]*:\s*(PASA|FALLA)\b", review, re.I)
    ids = [name.upper() for name, _ in results]
    review_complete = len(ids) == 6 and len(set(ids)) == 6
    # No sustituye comprobar cada hallazgo y su decisión con una persona.
    checks = [("ENT-1", composition, "composición y dependencia"),
              ("ENT-2", headings, "secciones del README"),
              ("ENT-3", documented, "nombres de configuración explicados"),
              ("ENT-4", existing, "enlaces locales del README"),
              ("ENT-5", port_docs, "puertos documentados"),
              ("ENT-6", review_complete, "resultados de revisión humana")]
    for name, passed, detail in checks:
        print(f"{'PASA' if passed else 'FALLA'} {name}: {detail}")
    print("NO EVALUADO ENT-7: no se inspeccionan credenciales ni se garantiza ausencia de secretos")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
