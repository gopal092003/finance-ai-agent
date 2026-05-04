# app/rag/schemas/document.py

from pydantic import BaseModel
from typing import Optional, Dict, Any


class Document(BaseModel):
    id: str
    text: str
    metadata: Optional[Dict[str, Any]] = {}