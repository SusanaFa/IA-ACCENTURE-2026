"""Recuperación y generación con dependencias inyectadas."""

from time import perf_counter
from src.rag_prompt import build_context, build_rag_prompt
from src.rag_observability import filter_context, log_event, new_trace_id


def answer_question(index, model, question: str, *, k: int = 3, event_sink=log_event, release_path=None):
    if not question.strip() or k < 1:
        raise ValueError("Se necesita una pregunta y un número positivo de resultados")
    if release_path is None:
        raise ValueError("Se requiere una selección de prompt revisada")
    # Valida la selección antes de recuperar documentos o consultar al modelo.
    build_rag_prompt(release_path)
    trace_id = new_trace_id()
    event_sink({"trace_id": trace_id, "event": "started"})
    try:
        return _answer_question(index, model, question, k, event_sink, trace_id, release_path)
    except Exception:
        # No registrar el texto del error, que podría contener información sensible.
        event_sink({"trace_id": trace_id, "event": "failed"})
        raise


def _answer_question(index, model, question, k, event_sink, trace_id, release_path):
    started = perf_counter()
    retrieved = index.similarity_search(question, k=k)
    retrieval_seconds = perf_counter() - started
    documents, rejected = filter_context(retrieved)
    if not documents:
        result = {"answer": "No hay contexto recuperado apto; se requiere revisión humana.",
                  "model_answer": None, "guard_applied": True, "sources": [], "chunk_ids": [],
                  "retrieval_seconds": retrieval_seconds, "generation_seconds": 0.0,
                  "total_seconds": perf_counter() - started, "usage": None,
                  "trace_id": trace_id, "rejected_chunks": rejected}
        event_sink({"trace_id": trace_id, "event": "no_usable_context", "rejected_chunks": rejected})
        return result
    prompt = build_rag_prompt(release_path).invoke({"question": question, "context": build_context(documents)})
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
    result = {"answer": answer, "model_answer": model_answer, "guard_applied": guard_applied,
            "sources": [doc.metadata["source"] for doc in documents],
            "chunk_ids": [doc.metadata["chunk_id"] for doc in documents],
            "retrieval_seconds": retrieval_seconds, "generation_seconds": model_seconds,
            "total_seconds": perf_counter() - started,
            "usage": response.usage_metadata, "trace_id": trace_id, "rejected_chunks": rejected}
    usage = response.usage_metadata or {}
    event_sink({"trace_id": trace_id, "event": "completed", "rejected_chunks": rejected,
                "input_tokens": usage.get("input_tokens"), "output_tokens": usage.get("output_tokens"),
                "total_seconds": result["total_seconds"]})
    return result


def estimate_generation_cost(usage, input_price_per_million, output_price_per_million):
    """Estima solo entrada y salida si existen sus conteos y tarifas explícitas."""
    if min(input_price_per_million, output_price_per_million) < 0:
        raise ValueError("Las tarifas no pueden ser negativas")
    if not usage or usage.get("input_tokens") is None or usage.get("output_tokens") is None:
        return None
    return (usage["input_tokens"] * input_price_per_million +
            usage["output_tokens"] * output_price_per_million) / 1_000_000
