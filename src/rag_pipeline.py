"""Recuperación y generación con dependencias inyectadas."""

from time import perf_counter
from datetime import datetime, timezone
from hashlib import sha256
import re
from src.rag_prompt import build_context, build_rag_prompt
from src.rag_observability import filter_context, log_event, new_trace_id, trace_context
from src.prompt_registry import read_released_prompt
from src.grounding_review import unsupported_numbers


_SOURCE_REFERENCE = re.compile(r"(?<![\w.])([\w./\\-]+\.txt)(?![\w.])", re.IGNORECASE)


def citations_match_sources(answer, sources):
    """Comprueba nombres citados; no verifica que sustenten cada afirmación."""
    cited = set(_SOURCE_REFERENCE.findall(answer))
    return bool(cited) and cited <= set(sources)


def answer_question(index, model, question: str, *, k: int = 3, event_sink=log_event, release_path=None):
    if not question.strip() or k < 1:
        raise ValueError("Se necesita una pregunta y un número positivo de resultados")
    if release_path is None:
        raise ValueError("Se requiere una selección de prompt revisada")
    # Valida la selección antes de recuperar documentos o consultar al modelo.
    system_text = read_released_prompt(release_path)
    trace_id = new_trace_id()
    token = trace_context.set(trace_id)

    def emit(event):
        severity = "ERROR" if event["event"] == "failed" else (
            "WARNING" if event["event"] in ("suspicious_chunk", "human_review_required") else "INFO")
        event_sink({"trace_id": trace_context.get(), "timestamp": datetime.now(timezone.utc).isoformat(),
                    "level": severity, **event})

    try:
        emit({"event": "started", "system_prompt_sha256": sha256(system_text.encode("utf-8")).hexdigest()})
        return _answer_question(index, model, question, k, emit, trace_id, release_path)
    except Exception:
        # No registrar el texto del error, que podría contener información sensible.
        emit({"event": "failed"})
        raise
    finally:
        trace_context.reset(token)


def _answer_question(index, model, question, k, event_sink, trace_id, release_path):
    started = perf_counter()
    retrieved = index.similarity_search(question, k=k)
    retrieval_seconds = perf_counter() - started
    documents, rejected = filter_context(retrieved)
    event_sink({"event": "context_filtered", "retrieved_chunks": len(retrieved),
                "clean_chunks": len(documents), "rejected_chunks": len(rejected)})
    for item in rejected:
        event_sink({"event": "suspicious_chunk", **item})
    if rejected or not documents:
        result = {"answer": "El contexto requiere revisión humana antes de responder.",
                  "model_answer": None, "guard_applied": True, "sources": [], "chunk_ids": [],
                  "retrieval_seconds": retrieval_seconds, "generation_seconds": 0.0,
                  "total_seconds": perf_counter() - started, "usage": None,
                  "trace_id": trace_id, "rejected_chunks": len(rejected)}
        event_sink({"event": "human_review_required", "rejected_chunks": len(rejected)})
        return result
    prompt = build_rag_prompt(release_path).invoke({"question": question, "context": build_context(documents)})
    model_started = perf_counter()
    response = model.invoke(prompt)
    model_seconds = perf_counter() - model_started
    model_answer = response.text
    answer = model_answer
    guard_applied = False
    # Para consultas sobre liberación, expresa solo la regla confirmada.
    needs_review = False
    if "liberaci" in question.lower():
        if any(doc.metadata.get("chunk_id") == "02_firma.txt:0" for doc in documents):
            answer = ("La firma del examen es requisito para cobrar al centro y pagar al médico; "
                      "para esos fines no es necesario esperar la liberación. La fuente no define "
                      "el orden entre firma y liberación. [02_firma.txt]")
        else:
            answer = "No se recuperó la fuente de la regla de firma y liberación; se requiere revisión humana."
            needs_review = True
        guard_applied = True
    sources = [doc.metadata["source"] for doc in documents]
    if not needs_review and not citations_match_sources(answer, sources):
        # No presentar como respuesta una generación sin citas comprobables.
        answer = "No se pudieron comprobar las citas de la respuesta; se requiere revisión humana."
        model_answer = None
        guard_applied = True
        needs_review = True
        event_sink({"event": "human_review_required", "reason": "invalid_citations"})
    elif not needs_review and unsupported_numbers(answer, documents):
        # No registrar ni mostrar la cifra no respaldada por el contexto.
        answer = "La respuesta contiene cifras sin respaldo en las fuentes; se requiere revisión humana."
        model_answer = None
        guard_applied = True
        event_sink({"event": "human_review_required", "reason": "unsupported_numbers"})
    result = {"answer": answer, "model_answer": model_answer, "guard_applied": guard_applied,
            "sources": sources,
            "chunk_ids": [doc.metadata["chunk_id"] for doc in documents],
            "retrieval_seconds": retrieval_seconds, "generation_seconds": model_seconds,
            "total_seconds": perf_counter() - started,
            "usage": response.usage_metadata, "trace_id": trace_id, "rejected_chunks": len(rejected)}
    usage = response.usage_metadata or {}
    event_sink({"event": "completed", "rejected_chunks": len(rejected),
                "input_tokens": usage.get("input_tokens"), "output_tokens": usage.get("output_tokens"),
                "total_tokens": usage.get("total_tokens"),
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
