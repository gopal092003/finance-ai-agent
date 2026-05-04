# app/rag/processors/chunker.py

from typing import List
from app.rag.schemas import Document


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks


def chunk_documents(documents: List[Document]) -> List[Document]:
    chunked_docs: List[Document] = []

    for doc in documents:
        chunks = chunk_text(doc.text)

        for i, chunk in enumerate(chunks):
            chunked_docs.append(
                Document(
                    id=f"{doc.id}_{i}",
                    text=chunk,
                    metadata=doc.metadata,
                )
            )

    return chunked_docs