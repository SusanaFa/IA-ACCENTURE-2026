"""Comprobación parcial de cifras en respuestas de práctica."""

import re

_NUMBER = re.compile(r"(?<![\w.])\d+(?:[.,]\d+)?(?!\w)")


def unsupported_numbers(answer, documents):
    """Detecta cifras ausentes del contexto; no evalúa significado ni unidades."""
    normalized_answer = answer
    for document in documents:
        source = document.metadata.get("source")
        if isinstance(source, str) and source:
            normalized_answer = normalized_answer.replace(source, "")
    cited_numbers = set(_NUMBER.findall(normalized_answer))
    context_numbers = set(_NUMBER.findall("\n".join(document.page_content for document in documents)))
    return cited_numbers - context_numbers
