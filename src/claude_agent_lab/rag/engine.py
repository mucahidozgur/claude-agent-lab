"""RAG engine: ingest text files into ChromaDB and answer questions over them."""

from __future__ import annotations

import re
from pathlib import Path
from typing import TYPE_CHECKING

import chromadb

from claude_agent_lab import llm

if TYPE_CHECKING:
    from chromadb.api import Collection

CHROMA_DIR = Path(__file__).resolve().parents[3] / "data" / "chroma"
COLLECTION_NAME = "knowledge_base"

_SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+")


def _get_collection() -> Collection:
    """Return the persistent knowledge-base collection, creating it if needed."""
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    return client.get_or_create_collection(COLLECTION_NAME)


def _split_into_chunks(text: str, max_chars: int = 500) -> list[str]:
    """Split text into sentence-based chunks no longer than max_chars each."""
    chunks: list[str] = []
    current: list[str] = []
    current_len = 0
    for sentence in _SENTENCE_SPLIT.split(text.strip()):
        if current and current_len + len(sentence) > max_chars:
            chunks.append(" ".join(current))
            current = []
            current_len = 0
        current.append(sentence)
        current_len += len(sentence)
    if current:
        chunks.append(" ".join(current))
    return chunks


def ingest_docs(doc_dir: str) -> None:
    """Chunk every .txt file in doc_dir and upsert the chunks into ChromaDB."""
    doc_path = Path(doc_dir)
    files = sorted(doc_path.glob("*.txt"))
    if not files:
        print(f"No .txt files found in {doc_path}")
        return

    ids: list[str] = []
    documents: list[str] = []
    metadatas: list[dict[str, str]] = []

    for file_path in files:
        text = file_path.read_text(encoding="utf-8")
        for i, chunk in enumerate(_split_into_chunks(text)):
            ids.append(f"{file_path.name}-{i}")
            documents.append(chunk)
            metadatas.append({"filename": file_path.name})

    _get_collection().upsert(ids=ids, documents=documents, metadatas=metadatas)
    print(f"Ingested {len(documents)} chunks from {len(files)} files into {COLLECTION_NAME!r}")


def query_rag(user_query: str) -> str:
    """Retrieve the top 2 relevant chunks, build a grounded prompt, and ask the LLM."""
    collection = _get_collection()
    results = collection.query(query_texts=[user_query], n_results=2)

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    if not documents:
        return "No relevant context found in the knowledge base."

    context_parts: list[str] = []
    for doc, meta in zip(documents, metadatas):
        filename = meta.get("filename", "unknown") if meta else "unknown"
        context_parts.append(f"Source: {filename} - Content: {doc}")

    prompt = (
        "Answer the question based ONLY on the following context. Cite the source file.\n"
        f"Context: {'\n'.join(context_parts)}\n"
        f"Question: {user_query}"
    )
    return llm.ask(prompt)
