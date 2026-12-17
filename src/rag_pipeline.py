"""Recuperación y generación con dependencias inyectadas."""

from time import perf_counter
from src.rag_prompt import build_context, build_rag_prompt


def answer_question(index, model, question: str, *, k: int = 3):
    if not question.strip() or k < 1:
        raise ValueError("Se necesita una pregunta y un número positivo de resultados")
    started = perf_counter()
    documents = index.similarity_search(question, k=k)
    retrieval_seconds = perf_counter() - started
    prompt = build_rag_prompt().invoke({"question": question, "context": build_context(documents)})
    model_started = perf_counter()
    response = model.invoke(prompt)
    model_seconds = perf_counter() - model_started
    return {"answer": response.text, "sources": [doc.metadata["source"] for doc in documents],
            "chunk_ids": [doc.metadata["chunk_id"] for doc in documents],
            "retrieval_seconds": retrieval_seconds, "generation_seconds": model_seconds,
            "total_seconds": perf_counter() - started,
            "usage": response.usage_metadata}


def estimate_generation_cost(usage, input_price_per_million, output_price_per_million):
    """Estima solo entrada y salida si existen sus conteos y tarifas explícitas."""
    if min(input_price_per_million, output_price_per_million) < 0:
        raise ValueError("Las tarifas no pueden ser negativas")
    if not usage or usage.get("input_tokens") is None or usage.get("output_tokens") is None:
        return None
    return (usage["input_tokens"] * input_price_per_million +
            usage["output_tokens"] * output_price_per_million) / 1_000_000
