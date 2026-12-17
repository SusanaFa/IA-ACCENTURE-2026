"""Versiones verificables del prompt del prototipo, sin despliegue automático."""

from hashlib import sha256
from src.rag_prompt import SYSTEM_PROMPT_V1, SYSTEM_PROMPT_V2


VERSIONS = {"v1": SYSTEM_PROMPT_V1, "v2": SYSTEM_PROMPT_V2}


def describe_version(version: str) -> dict:
    text = VERSIONS[version]
    return {"version": version, "sha256": sha256(text.encode("utf-8")).hexdigest(), "text": text}
