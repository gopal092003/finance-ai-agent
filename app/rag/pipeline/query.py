# app/rag/pipeline/query.py

from typing import Dict, Any, List

from app.rag.pipeline.retrieve import retrieve


def query_rag(query: str, k: int = 5) -> Dict[str, Any]:
    docs = retrieve(query, k=k)

    context: List[str] = [doc.text for doc in docs]

    return {
        "query": query,
        "context": context,
        "num_docs": len(context),
    }