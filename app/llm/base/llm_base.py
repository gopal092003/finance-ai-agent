# app/llm/base/llm_base.py

from abc import ABC, abstractmethod
from typing import Optional


class BaseLLM(ABC):
    """
    Base interface for all LLM providers.
    """

    @abstractmethod
    def generate(
        self,
        prompt: str,
        temperature: float = 0.2,
        max_tokens: int = 512,
    ) -> str:
        """Generate text from prompt."""
        raise NotImplementedError