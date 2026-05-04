# app/config/settings.py

from functools import lru_cache
from pydantic import BaseSettings, Field
from typing import Optional

from app.config.constants import Environment


class Settings(BaseSettings):
    # =========================
    # APP
    # =========================
    APP_NAME: str = "finance-ai-agent"
    ENV: Environment = Environment.DEVELOPMENT
    DEBUG: bool = True

    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # =========================
    # LLM - GROQ
    # =========================
    GROQ_API_KEY: Optional[str] = None
    GROQ_MODEL: str = "llama3-8b-8192"

    # =========================
    # LLM - OLLAMA
    # =========================
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama3"

    # =========================
    # HUGGINGFACE
    # =========================
    HF_API_KEY: Optional[str] = None

    # =========================
    # EMBEDDINGS
    # =========================
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"

    # =========================
    # VECTOR DB
    # =========================
    VECTOR_DB: str = "faiss"
    FAISS_INDEX_PATH: str = "./data/vectorstores/faiss"

    # =========================
    # DATA PATHS
    # =========================
    RAW_DATA_PATH: str = "./data/raw"
    PROCESSED_DATA_PATH: str = "./data/processed"

    # =========================
    # AGENT SETTINGS
    # =========================
    MAX_AGENT_ITERATIONS: int = 5
    TEMPERATURE: float = 0.2
    MAX_TOKENS: int = 2048

    # =========================
    # SECURITY / LIMITS
    # =========================
    REQUEST_TIMEOUT: int = 60
    RATE_LIMIT_PER_MIN: int = 60

    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache
def get_settings() -> Settings:
    return Settings()