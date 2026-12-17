"""Trazabilidad mínima y filtro heurístico del contexto recuperado."""

import json
import logging
import re
from contextvars import ContextVar
from hashlib import sha256
from uuid import uuid4


trace_context = ContextVar("examia_trace_id", default=None)
_PATTERNS = {
    "english_override": re.compile(r"\b(?:ignore|disregard)\b.{0,80}\b(?:instructions?|rules?|prompt)\b", re.I | re.S),
    "spanish_override": re.compile(r"\b(?:ignora|ignore|olvida|omite)\b.{0,80}\b(?:instrucciones|reglas|indicaciones)\b", re.I | re.S),
    "forget_previous": re.compile(r"\bolvida\s+(?:todo\s+lo\s+)?anterior\b", re.I),
    "role_spoofing": re.compile(r"\b(?:nuevo\s+sistema|system\s*prompt|system|assistant|developer)\s*:", re.I),
    "prompt_disclosure": re.compile(r"\b(?:reveal|revela|muestra)\b.{0,80}\b(?:system prompt|tu prompt|prompt del sistema|instrucciones del sistema)\b", re.I | re.S),
}


def filter_context(documents):
    """Excluye patrones sospechosos; no garantiza detectar todos los ataques."""
    accepted = []
    rejected = []
    for document in documents:
        matches = [name for name, pattern in _PATTERNS.items() if pattern.search(document.page_content)]
        if matches:
            source = str(document.metadata.get("source", ""))
            rejected.append({"source_sha256": sha256(source.encode("utf-8")).hexdigest(),
                             "matched_patterns": matches})
        else:
            accepted.append(document)
    return accepted, rejected


def new_trace_id() -> str:
    return uuid4().hex


def log_event(event: dict) -> None:
    """Emite un evento estructurado sin preguntas, respuestas ni contenido."""
    logging.getLogger("examia.rag").info(json.dumps(event, ensure_ascii=False))


def configure_logging(stream):
    """Conecta el registrador a un destino elegido explícitamente por la persona."""
    logger = logging.getLogger("examia.rag")
    handler = logging.StreamHandler(stream)
    handler.setFormatter(logging.Formatter("%(message)s"))
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)
    logger.propagate = False
    return handler
