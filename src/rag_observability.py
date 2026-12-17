"""Trazabilidad mínima y filtro heurístico del contexto recuperado."""

import json
import logging
import re
from uuid import uuid4


_PATTERNS = [
    re.compile(r"\b(?:ignore|disregard)\b.{0,80}\b(?:instructions?|rules?|prompt)\b", re.I | re.S),
    re.compile(r"\b(?:ignora|ignore|olvida|omite)\b.{0,80}\b(?:instrucciones|reglas|indicaciones)\b", re.I | re.S),
    re.compile(r"(?:^|\n)\s*(?:system|assistant|developer)\s*:", re.I),
    re.compile(r"\b(?:reveal|revela|muestra)\b.{0,80}\b(?:system prompt|prompt del sistema|instrucciones del sistema)\b", re.I | re.S),
]


def filter_context(documents):
    """Excluye patrones sospechosos; no garantiza detectar todos los ataques."""
    accepted = []
    rejected = 0
    for document in documents:
        if any(pattern.search(document.page_content) for pattern in _PATTERNS):
            rejected += 1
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
