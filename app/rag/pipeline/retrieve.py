# app/rag/pipeline/retrieve.py

from typing import List

from app.rag.schemas import Document
from app.rag.embeddings import HFEmbedder
from app.rag.vectorstores import FAISSStore
from app.config import get_settings


def retrieve(query: str, k: int = 5) -> List[Document]:
    settings = get_settings()

    embedder = HFEmbedder(settings.EMBEDDING_MODEL)
    query_embedding = embedder.embed([query])[0]

    store = FAISSStore(dim=len(query_embedding), index_path=settings.FAISS_INDEX_PATH)
    return store.search(query_embedding, k=k)