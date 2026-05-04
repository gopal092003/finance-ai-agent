# app/lifecycle.py

from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.config import get_settings, setup_logging


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifecycle handler.
    Initializes resources on startup and cleans up on shutdown.
    """
    settings = get_settings()

    # Setup logging
    setup_logging(debug=settings.DEBUG)

    # Startup logic
    print(f"Starting {settings.APP_NAME} in {settings.ENV} mode")

    yield

    # Shutdown logic
    print("Shutting down application")