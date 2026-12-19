"""Compara la referencia con ejemplos actuales de la API simulada en memoria."""

import re
import tempfile
from pathlib import Path
from generar_api_md import generate


def normalize(text):
    return re.sub(r"Generado en UTC: [^\s]+", "Generado en UTC: <fecha>", text)


def main():
    current = Path("docs/api.md")
    if not current.is_file():
        print("FALLA: no existe docs/api.md")
        return 1
    with tempfile.TemporaryDirectory(prefix="examia-api-doc-") as directory:
        fresh = Path(directory) / "api.md"
        generate(fresh)
        matches = normalize(current.read_text(encoding="utf-8")) == normalize(fresh.read_text(encoding="utf-8"))
    print(f"{'PASA' if matches else 'FALLA'}: ejemplos coherentes con la API simulada actual")
    print("No prueba Gemini ni el funcionamiento con datos reales.")
    return 0 if matches else 1


if __name__ == "__main__":
    raise SystemExit(main())
