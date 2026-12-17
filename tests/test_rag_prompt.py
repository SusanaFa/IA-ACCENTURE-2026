import pytest
from langchain_core.documents import Document

from src.rag_prompt import build_context, build_rag_prompt


def test_prompt_includes_retrieved_source_and_question():
    context = build_context([Document(page_content="La imputación está pendiente.", metadata={"source": "03_pendientes.txt"})])
    messages = build_rag_prompt().invoke({"question": "¿Cómo se imputa?", "context": context}).to_messages()
    assert "03_pendientes.txt" in messages[1].content
    assert "¿Cómo se imputa?" in messages[1].content
    assert "Cita" in messages[0].content


def test_empty_context_and_missing_source():
    assert "Sin documentos" in build_context([])
    with pytest.raises(ValueError):
        build_context([Document(page_content="Sin fuente")])
