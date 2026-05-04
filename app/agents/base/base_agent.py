# app/agents/base/base_agent.py

import logging
from abc import ABC, abstractmethod
from typing import Optional

from app.schemas.internal import AgentInput, AgentOutput
from app.llm.base import BaseLLM
from app.config import get_settings
from app.utils.decorators import timing, safe_execution


logger = logging.getLogger(__name__)


class BaseAgent(ABC):
    """
    Base class for all agents.
    Provides LLM access + standardized run interface.
    """

    def __init__(self, llm: Optional[BaseLLM] = None):
        self.settings = get_settings()
        self.llm = llm

    @abstractmethod
    def execute(self, input_data: AgentInput) -> AgentOutput:
        """
        Core logic of the agent.
        Must be implemented by all agents.
        """
        raise NotImplementedError

    @timing
    @safe_execution
    def run(self, input_data: AgentInput) -> AgentOutput:
        """
        Safe execution wrapper for agents.
        """
        if not isinstance(input_data, AgentInput):
            return AgentOutput(error="Invalid input type")

        try:
            result = self.execute(input_data)

            if not isinstance(result, AgentOutput):
                return AgentOutput(error="Invalid output type from agent")

            return result

        except Exception as e:
            logger.exception(f"Agent execution failed: {e}")
            return AgentOutput(error=str(e))

    def call_llm(self, prompt: str) -> str:
        """
        Helper method to call LLM safely.
        """
        if not self.llm:
            return ""

        try:
            return self.llm.generate(
                prompt=prompt,
                temperature=self.settings.TEMPERATURE,
                max_tokens=self.settings.MAX_TOKENS,
            )
        except Exception as e:
            logger.exception(f"LLM call failed: {e}")
            return ""