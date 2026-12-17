"""Versiones verificables del prompt del prototipo, sin despliegue automático."""

from hashlib import sha256
import json
from pathlib import Path
from src.rag_prompt import SYSTEM_PROMPT_V1, SYSTEM_PROMPT_V2


VERSIONS = {"v1": SYSTEM_PROMPT_V1, "v2": SYSTEM_PROMPT_V2}


def describe_version(version: str) -> dict:
    text = VERSIONS[version]
    return {"version": version, "sha256": sha256(text.encode("utf-8")).hexdigest(), "text": text}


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
