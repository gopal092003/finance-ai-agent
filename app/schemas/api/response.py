# app/schemas/api/response.py

from pydantic import BaseModel, Field
from typing import Optional, Any, Dict


class BaseResponse(BaseModel):
    success: bool = True
    message: Optional[str] = None


class UploadResponse(BaseResponse):
    file_id: Optional[str] = None
    filename: Optional[str] = None


class AnalysisResponse(BaseResponse):
    result: Optional[Dict[str, Any]] = None
    confidence: Optional[str] = None


class ReportResponse(BaseResponse):
    report: Optional[Dict[str, Any]] = None