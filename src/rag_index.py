"""Índice local persistente de documentos de práctica."""

from pathlib import Path
import hashlib
from langchain_chroma import Chroma

from src.rag_corpus import load_corpus, split_corpus


def corpus_fingerprint(corpus_dir: Path) -> str:
    """Identifica contenido y parámetros usados para construir el índice."""
    return _documents_fingerprint(load_corpus(corpus_dir))


def _documents_fingerprint(documents) -> str:
    digest = hashlib.sha256(b"examia-chunks:400:60:v1\0")
    for doc in documents:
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


def _load_index(index_dir: Path, embeddings):
    if not (Path(index_dir) / "chroma.sqlite3").is_file():
        raise FileNotFoundError("No se encontró un índice Chroma en la ruta indicada")
    return Chroma(persist_directory=str(index_dir), embedding_function=embeddings,
                  collection_name="examia", create_collection_if_not_exists=False)


def open_index(index_dir: Path, embeddings, *, corpus_dir: Path | None = None):
    """Abre un índice existente con el mismo modelo de embeddings."""
    index = _load_index(index_dir, embeddings)
    if (index._collection.metadata or {}).get("update_in_progress"):
        raise ValueError("La actualización del índice quedó incompleta; vuelve a ejecutarla")
    if corpus_dir is not None:
        metadata = index._collection.metadata or {}
        if metadata.get("corpus_sha256") != corpus_fingerprint(corpus_dir):
            raise ValueError("El índice no coincide con el corpus actual; actualízalo o crea uno nuevo")
    return index


def update_index(corpus_dir: Path, index_dir: Path, embeddings):
    """Sincroniza fragmentos locales; requiere el mismo modelo y un único escritor."""
    documents = load_corpus(corpus_dir)
    fingerprint = _documents_fingerprint(documents)
    chunks = split_corpus(documents)
    desired = {chunk.metadata["chunk_id"]: chunk for chunk in chunks}
    index = _load_index(index_dir, embeddings)
    collection = index._collection
    existing = collection.get(include=["documents", "metadatas"])
    stored = {item_id: (content, metadata) for item_id, content, metadata in
              zip(existing["ids"], existing["documents"], existing["metadatas"])}
    changed = [chunk for item_id, chunk in desired.items()
               if item_id not in stored or stored[item_id] != (chunk.page_content, chunk.metadata)]
    removed = sorted(set(stored) - set(desired))
    metadata = dict(collection.metadata or {})
    # Una interrupción deja el índice marcado para impedir su lectura normal.
    collection.modify(metadata={**metadata, "update_in_progress": True})
    if changed:
        index.add_documents(changed, ids=[chunk.metadata["chunk_id"] for chunk in changed])
    if removed:
        collection.delete(ids=removed)
    if corpus_fingerprint(corpus_dir) != fingerprint:
        raise ValueError("El corpus cambió durante la actualización; vuelve a ejecutarla")
    collection.modify(metadata={**metadata, "corpus_sha256": fingerprint, "update_in_progress": False})
    return {"updated": len(changed), "removed": len(removed), "unchanged": len(desired) - len(changed)}
