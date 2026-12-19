"""Adapta funciones existentes de Examia sin incluir lógica HTTP."""

import os
from pathlib import Path

from src.exam_tools import get_exam_rule, get_monthly_period


class ServiceUnavailable(Exception):
    pass


def get_rule(topic: str) -> str | None:
    if topic not in {"signature", "monthly_assignment", "rejected_exam"}:
        return None
    return get_exam_rule.invoke({"topic": topic})


def get_period(year: int, month: int) -> str:
    return get_monthly_period.invoke({"year": year, "month": month})


def public_query_result(result: dict, mode: str) -> dict:
    # Una fuente puede aportar varios fragmentos; mostrar su nombre una sola vez.
    return {"answer": result["answer"], "sources": list(dict.fromkeys(result["sources"])),
            "trace_id": result["trace_id"], "mode": mode}


def answer_practice_query(question: str) -> dict:
    # El índice y la selección se configuran explícitamente; no se lee .env.
    mode = os.getenv("EXAMIA_MODE", "real")
    if mode not in {"real", "simulated"}:
        raise ServiceUnavailable("Modo inválido")
    if mode == "simulated":
        from servicio.practice import PracticeIndex, PracticeModel
        from src.rag_pipeline import answer_question
        # Se necesita una selección local revisada también para el modo simulado.
        release_path = os.getenv("EXAMIA_PROMPT_RELEASE")
        if not release_path:
            raise ServiceUnavailable("Selección de prompt no configurada")
        result = answer_question(PracticeIndex(), PracticeModel(), question, release_path=release_path)
        return public_query_result(result, "simulated")
    index_path = os.getenv("EXAMIA_INDEX_DIR")
    release_path = os.getenv("EXAMIA_PROMPT_RELEASE")
    model_name = os.getenv("EXAMIA_GEMINI_MODEL")
    embedding_name = os.getenv("EXAMIA_EMBEDDING_MODEL")
    if not all((index_path, release_path, model_name, embedding_name)):
        raise ServiceUnavailable("Configuración incompleta")
    from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
    from src.rag_index import open_index
    from src.rag_pipeline import answer_question

    index = open_index(Path(index_path), GoogleGenerativeAIEmbeddings(model=embedding_name),
                       corpus_dir=Path("docs/rag_corpus"))
    result = answer_question(index, ChatGoogleGenerativeAI(model=model_name), question,
                             release_path=release_path)
    return public_query_result(result, "real")
