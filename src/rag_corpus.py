"""Carga y fragmentación local de documentos de práctica para RAG."""

from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_corpus(directory: Path) -> list[Document]:
    """Carga archivos de texto UTF-8 con una fuente relativa identificable."""
    directory = Path(directory)
    paths = sorted(directory.glob("*.txt"))
    if not paths:
        raise ValueError("El corpus no contiene archivos .txt")
    documents = []
    for path in paths:
        content = path.read_text(encoding="utf-8").strip()
        if not content:
            raise ValueError(f"El documento {path.name} está vacío")
        documents.append(Document(page_content=content, metadata={"source": path.name}))
    return documents


def split_corpus(documents: list[Document], *, chunk_size: int = 400, chunk_overlap: int = 60) -> list[Document]:
    """Divide por caracteres conservando la fuente de cada fragmento."""
    if chunk_size <= 0 or chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError("El tamaño y el solapamiento de fragmentos no son válidos")
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap,
                                               add_start_index=True)
    chunks = splitter.split_documents(documents)
    for chunk in chunks:
        chunk.metadata["chunk_id"] = f"{chunk.metadata['source']}:{chunk.metadata['start_index']}"
    return chunks
