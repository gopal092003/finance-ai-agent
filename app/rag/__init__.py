# app/rag/__init__.py

from .pipeline import ingest_texts, retrieve, query_rag

__all__ = ["ingest_texts", "retrieve", "query_rag"]