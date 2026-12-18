"""Recuperación y modelo deterministas para integración con corpus ficticio."""

import re
import unicodedata
from pathlib import Path
from langchain_core.messages import AIMessage
from src.rag_corpus import load_corpus, split_corpus


def normalize(text):
    decomposed = unicodedata.normalize("NFKD", text.lower())
    return "".join(character for character in decomposed if not unicodedata.combining(character))


class PracticeIndex:
    """Selecciona documentos por temas explícitos sin llamar a un proveedor."""
    TOPICS = {
        "02_firma.txt": ("firma", "firmado", "liberacion", "cobrar", "pagar"),
        "01_periodo.txt": ("periodo", "mes", "mensual", "imputacion"),
        "03_pendientes.txt": ("rechazo", "rechazado", "rechazados", "imputacion"),
        "04_alcance.txt": ("inteligencia artificial", "resumen", "examia"),
        "05_agente.txt": ("agente", "memoria", "pagos"),
    }

    def __init__(self, corpus_dir=Path("docs/rag_corpus")):
        self.chunks = split_corpus(load_corpus(corpus_dir))

    def similarity_search(self, question, k=3):
        text = normalize(question)
        # El corpus de práctica no contiene recuentos de operaciones reales.
        if re.search(r"\bcuant[oa]s?\b", text):
            return []
        matched = {source for source, terms in self.TOPICS.items() if any(
            re.search(r"(?<!\w)" + re.escape(term) + r"(?!\w)", text) for term in terms)}
        return [chunk for chunk in self.chunks if chunk.metadata["source"] in matched][:k]


class PracticeModel:
    """Devuelve texto del primer fragmento; es un doble, no un modelo real."""

    def invoke(self, prompt):
        text = prompt.to_string()
        match = re.search(r"Fuente: ([^\n]+)\nContenido:\n(.*?)(?:\n\nFuente:|\n--- FIN CONTEXTO)", text, re.S)
        if not match:
            return AIMessage(content="No hay fuente verificable.")
        return AIMessage(content=f"{match.group(2).strip()} [{match.group(1)}]")
