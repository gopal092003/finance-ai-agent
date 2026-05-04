# app/agents/orchestrator/planner.py

from typing import List

from app.agents.base.agent_types import AgentType


class Planner:
    """
    Simple rule-based planner.
    Decides which agents to run based on input.
    """

    def plan(self, query: str = "", use_rag: bool = True) -> List[AgentType]:
        steps: List[AgentType] = []

        # If query exists, start with research
        if query and use_rag:
            steps.append(AgentType.RESEARCH)

        # Always run finance analysis
        steps.append(AgentType.FINANCE)

        # Always generate report at end
        steps.append(AgentType.EDITOR)

        return steps