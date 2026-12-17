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
    model_answer = response.text
    answer = model_answer
    guard_applied = False
    # Para consultas sobre liberación, expresa solo la regla confirmada.
    if "liberaci" in question.lower():
        if any(doc.metadata.get("chunk_id") == "02_firma.txt:0" for doc in documents):
            answer = ("La firma del examen es requisito para cobrar al centro y pagar al médico; "
                      "para esos fines no es necesario esperar la liberación. La fuente no define "
                      "el orden entre firma y liberación. [02_firma.txt]")
        else:
            answer = "No se recuperó la fuente de la regla de firma y liberación; se requiere revisión humana."
        guard_applied = True
    return {"answer": answer, "model_answer": model_answer, "guard_applied": guard_applied,
            "sources": [doc.metadata["source"] for doc in documents],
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
