"""Índice local persistente de documentos de práctica."""

from pathlib import Path
from langchain_chroma import Chroma

from src.rag_corpus import load_corpus, split_corpus


def create_index(corpus_dir: Path, index_dir: Path, embeddings):
    """Crea un índice nuevo; no reemplaza ni amplía uno existente."""
    chunks = split_corpus(load_corpus(corpus_dir))
    # Se reserva la carpeta para no alterar un índice previo.
    Path(index_dir).mkdir(parents=True, exist_ok=False)
    return Chroma.from_documents(chunks, ids=[chunk.metadata["chunk_id"] for chunk in chunks], embedding=embeddings,
                                 persist_directory=str(index_dir), collection_name="examia")


def open_index(index_dir: Path, embeddings):
    """Abre un índice existente con el mismo modelo de embeddings."""
    if not (Path(index_dir) / "chroma.sqlite3").is_file():
        raise FileNotFoundError("No se encontró un índice Chroma en la ruta indicada")
    return Chroma(persist_directory=str(index_dir), embedding_function=embeddings,
                  collection_name="examia")
