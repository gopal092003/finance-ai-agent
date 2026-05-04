# app/api/v1/__init__.py

from fastapi import APIRouter

from app.api.v1.endpoints import (
    health_router,
    upload_router,
    analysis_router,
    report_router,
)

router = APIRouter()

router.include_router(health_router, tags=["health"])
router.include_router(upload_router, tags=["upload"])
router.include_router(analysis_router, tags=["analysis"])
router.include_router(report_router, tags=["report"])

__all__ = ["router"]