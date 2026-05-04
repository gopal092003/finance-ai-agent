# app/config/constants.py

from enum import Enum


class Environment(str, Enum):
    DEVELOPMENT = "development"
    PRODUCTION = "production"
    TESTING = "testing"


# Supported LLM Providers
class LLMProvider(str, Enum):
    GROQ = "groq"
    OLLAMA = "ollama"
    HUGGINGFACE = "huggingface"


# Default values
DEFAULT_TEMPERATURE = 0.2
DEFAULT_MAX_TOKENS = 2048
DEFAULT_TIMEOUT = 60


# Vector DB types
class VectorDB(str, Enum):
    FAISS = "faiss"


# File limits (can be tuned)
MAX_UPLOAD_SIZE_MB = 10
ALLOWED_FILE_TYPES = ["pdf", "csv", "txt"]