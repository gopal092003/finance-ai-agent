# app/api/v1/endpoints/__init__.py

from .health import router as health_router
from .upload import router as upload_router
from .analysis import router as analysis_router
from .report import router as report_router

__all__ = [
    "health_router",
    "upload_router",
    "analysis_router",
    "report_router",
]