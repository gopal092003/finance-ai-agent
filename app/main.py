# app/main.py

from fastapi import FastAPI

from app.api import api_router
from app.lifecycle import lifespan
from app.config import get_settings


def create_app() -> FastAPI:
    settings = get_settings()

    app = FastAPI(
        title=settings.APP_NAME,
        debug=settings.DEBUG,
        lifespan=lifespan,
    )

    # Include API routes
    app.include_router(api_router)

    return app


app = create_app()