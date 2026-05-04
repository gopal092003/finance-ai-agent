# app/schemas/api/request.py

from pydantic import BaseModel, Field
from typing import Optional, List


class UploadRequest(BaseModel):
    """Metadata for uploaded files (if needed)."""

    source: Optional[str] = Field(default="manual", description="Source of data upload")


class AnalysisRequest(BaseModel):
    """Request to trigger agent analysis."""

    query: Optional[str] = Field(default=None, description="Optional user query")
    use_rag: bool = Field(default=True, description="Whether to use RAG retrieval")
    max_iterations: Optional[int] = Field(default=None)


class ReportRequest(BaseModel):
    """Request to generate a report."""

    report_type: Optional[str] = Field(default="summary")
    include_insights: bool = True
    include_actions: bool = True