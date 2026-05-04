# app/schemas/api/__init__.py

from .request import (
    UploadRequest,
    AnalysisRequest,
    ReportRequest,
)

from .response import (
    BaseResponse,
    UploadResponse,
    AnalysisResponse,
    ReportResponse,
)

__all__ = [
    "UploadRequest",
    "AnalysisRequest",
    "ReportRequest",
    "BaseResponse",
    "UploadResponse",
    "AnalysisResponse",
    "ReportResponse",
]