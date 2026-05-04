# app/rag/processors/cleaner.py

from typing import List
from app.rag.schemas import Document


def clean_documents(documents: List[Document]) -> List[Document]:
    cleaned = []

    for doc in documents:
        text = " ".join(doc.text.split())
        if text:
            cleaned.append(Document(id=doc.id, text=text, metadata=doc.metadata))

    return cleaned