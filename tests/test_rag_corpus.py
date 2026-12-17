from pathlib import Path

import pytest
from langchain_core.documents import Document

from src.rag_corpus import load_corpus, split_corpus


def test_example_corpus_preserves_five_sources_and_pending_rules():
    docs = load_corpus(Path("docs/rag_corpus"))
    chunks = split_corpus(docs, chunk_size=180, chunk_overlap=30)
    assert len(docs) == 5
    assert {chunk.metadata["source"] for chunk in chunks} == {doc.metadata["source"] for doc in docs}
    assert all(0 < len(chunk.page_content) <= 180 for chunk in chunks)
    assert any("pendiente" in doc.page_content.lower() for doc in docs)


def test_empty_corpus_and_invalid_overlap_are_rejected(tmp_path):
    with pytest.raises(ValueError):
        load_corpus(tmp_path)
    with pytest.raises(ValueError):
        split_corpus([Document(page_content="Texto")], chunk_size=20, chunk_overlap=20)
