# app/rag/pipeline/ingest.py

from typing import List
from uuid import uuid4

from app.rag.schemas import Document
from app.rag.processors import clean_documents, chunk_documents
from app.rag.embeddings import HFEmbedder
from app.rag.vectorstores import FAISSStore
from app.config import get_settings


def ingest_texts(texts: List[str]) -> None:
    settings = get_settings()

    docs = [
        Document(id=str(uuid4()), text=text, metadata={})
        for text in texts
    ]

    docs = clean_documents(docs)
    docs = chunk_documents(docs)

    embedder = HFEmbedder(settings.EMBEDDING_MODEL)
    embeddings = embedder.embed([doc.text for doc in docs])

    dim = len(embeddings[0]) if embeddings else 384
    store = FAISSStore(dim=dim, index_path=settings.FAISS_INDEX_PATH)

    store.add(embeddings, docs)