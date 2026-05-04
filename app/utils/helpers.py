# app/utils/helpers.py

from typing import Any, Dict
import uuid
import time


def generate_request_id() -> str:
    """Generate a unique request ID."""
    return str(uuid.uuid4())


def get_timestamp() -> float:
    """Return current timestamp."""
    return time.time()


def safe_get(d: Dict[str, Any], key: str, default: Any = None) -> Any:
    """Safely get value from dict."""
    if not isinstance(d, dict):
        return default
    return d.get(key, default)


def truncate_text(text: str, max_length: int = 1000) -> str:
    """Truncate text safely."""
    if not text:
        return ""
    if len(text) <= max_length:
        return text
    return text[:max_length].rstrip() + "..."