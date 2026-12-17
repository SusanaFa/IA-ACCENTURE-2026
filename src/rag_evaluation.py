"""Métricas de recuperación a nivel de identificador de fragmento."""


def retrieval_metrics(retrieved_sources, relevant_sources):
    """Calcula precisión y recall de identificadores únicos frente a etiquetas humanas."""
    retrieved, relevant = set(retrieved_sources), set(relevant_sources)
    if not relevant:
        raise ValueError("Se necesita al menos una fuente relevante")
    matches = len(retrieved & relevant)
    return {"precision": matches / len(retrieved) if retrieved else 0.0,
            "recall": matches / len(relevant), "retrieved": sorted(retrieved),
            "relevant": sorted(relevant)}
