"""Índice local persistente de documentos de práctica."""

from pathlib import Path
import hashlib
from langchain_chroma import Chroma

from src.rag_corpus import load_corpus, split_corpus


def corpus_fingerprint(corpus_dir: Path) -> str:
    """Identifica contenido y parámetros usados para construir el índice."""
    digest = hashlib.sha256(b"examia-chunks:400:60:v1\0")
    for doc in load_corpus(corpus_dir):
        for value in (doc.metadata["source"], doc.page_content):
            encoded = value.encode("utf-8")
            digest.update(len(encoded).to_bytes(8, "big"))
            digest.update(encoded)
    return digest.hexdigest()


def create_index(corpus_dir: Path, index_dir: Path, embeddings):
    """Crea un índice nuevo; no reemplaza ni amplía uno existente."""
    chunks = split_corpus(load_corpus(corpus_dir))
    # Se reserva la carpeta para no alterar un índice previo.
    Path(index_dir).mkdir(parents=True, exist_ok=False)
    return Chroma.from_documents(chunks, ids=[chunk.metadata["chunk_id"] for chunk in chunks], embedding=embeddings,
                                 persist_directory=str(index_dir), collection_name="examia",
                                 collection_metadata={"corpus_sha256": corpus_fingerprint(corpus_dir)})


def open_index(index_dir: Path, embeddings, *, corpus_dir: Path | None = None):
    """Abre un índice existente con el mismo modelo de embeddings."""
    if not (Path(index_dir) / "chroma.sqlite3").is_file():
        raise FileNotFoundError("No se encontró un índice Chroma en la ruta indicada")
    index = Chroma(persist_directory=str(index_dir), embedding_function=embeddings,
                   collection_name="examia", create_collection_if_not_exists=False)
    if corpus_dir is not None:
        metadata = index._collection.metadata or {}
        if metadata.get("corpus_sha256") != corpus_fingerprint(corpus_dir):
            raise ValueError("El índice no coincide con el corpus actual; crea un índice nuevo")
    return index
