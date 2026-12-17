"""Versiones verificables del prompt del prototipo, sin despliegue automático."""

from hashlib import sha256
import json
from difflib import unified_diff
from pathlib import Path
from src.rag_prompt import SYSTEM_PROMPT_V1, SYSTEM_PROMPT_V2


VERSIONS = {"v1": SYSTEM_PROMPT_V1, "v2": SYSTEM_PROMPT_V2}
VERSION_METADATA = {
    "v1": {"date": "2026-12-17", "origin_commit": "e790fb1", "author": None,
           "note": "Versión inicial del prompt RAG", "validated_model": None},
    "v2": {"date": "2026-12-17", "origin_commit": "30614c9", "author": None,
           "note": "Aclara la regla de firma y liberación tras una respuesta ambigua",
           "validated_model": "gemini-3.1-flash-lite"},
}


def describe_version(version: str) -> dict:
    text = VERSIONS[version]
    return {"version": version, "sha256": sha256(text.encode("utf-8")).hexdigest(),
            "text": text, **VERSION_METADATA[version]}


def latest_version() -> dict:
    """Devuelve la última versión registrada, sin inferir cuál fue aprobada."""
    return describe_version(next(reversed(VERSIONS)))


def diff_versions(previous: str, current: str) -> list[str]:
    """Compara palabras entre dos versiones de la instrucción de sistema."""
    return list(unified_diff(VERSIONS[previous].split(), VERSIONS[current].split(),
                             fromfile=previous, tofile=current, lineterm=""))


def read_released_prompt(path: str) -> str:
    """Lee una selección local y verifica que coincida con una versión conocida."""
    record = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(record, dict) or set(record) != {"version", "sha256"}:
        raise ValueError("Selección de prompt inválida")
    try:
        candidate = describe_version(record["version"])
    except (KeyError, TypeError) as error:
        raise ValueError("Versión de prompt desconocida") from error
    if record["sha256"] != candidate["sha256"]:
        raise ValueError("La huella del prompt no coincide")
    return candidate["text"]
