# app/api/v1/deps.py

from typing import Optional

from app.llm.providers import GroqLLM, OllamaLLM
from app.config import get_settings


def get_llm():
    """
    Dependency to provide LLM instance.
    Falls back to Ollama if Groq is not configured.
    """
    settings = get_settings()

    if settings.GROQ_API_KEY:
        try:
            return GroqLLM()
        except Exception:
            pass

    return OllamaLLM()