# app/utils/decorators.py

import time
import logging
from functools import wraps
from typing import Callable, Any


logger = logging.getLogger(__name__)


def timing(func: Callable) -> Callable:
    """Measure execution time of a function."""

    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        logger.info(f"{func.__name__} executed in {end - start:.4f}s")
        return result

    return wrapper


def safe_execution(func: Callable) -> Callable:
    """
    Catch exceptions and return safe output.
    Useful for agents / LLM calls.
    """

    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        try:
            return func(*args, **kwargs)
        except Exception as e:
            logger.exception(f"Error in {func.__name__}: {e}")
            return {"error": str(e)}

    return wrapper