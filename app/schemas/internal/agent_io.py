# app/schemas/internal/agent_io.py

from pydantic import BaseModel, Field
from typing import Any, Dict, List, Optional


class AgentInput(BaseModel):
    """Standard input passed between agents."""

    query: Optional[str] = None
    data: Optional[Dict[str, Any]] = None
    documents: Optional[List[Dict[str, Any]]] = None
    metadata: Optional[Dict[str, Any]] = None


class AgentOutput(BaseModel):
    """Standard output returned by agents."""

    result: Optional[Dict[str, Any]] = None
    logs: Optional[List[str]] = []
    confidence: Optional[str] = None
    error: Optional[str] = None