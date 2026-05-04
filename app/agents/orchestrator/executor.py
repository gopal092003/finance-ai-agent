# app/agents/orchestrator/executor.py

from typing import Dict, List

from app.schemas.internal import AgentInput, AgentOutput
from app.agents.base.agent_types import AgentType
from app.agents.research import ResearchAgent
from app.agents.finance import FinanceAgent
from app.agents.editor import EditorAgent


class Executor:
    """
    Executes agents in sequence.
    """

    def __init__(self, llm=None):
        self.llm = llm

    def _get_agent(self, agent_type: AgentType):
        if agent_type == AgentType.RESEARCH:
            return ResearchAgent(llm=self.llm)
        if agent_type == AgentType.FINANCE:
            return FinanceAgent(llm=self.llm)
        if agent_type == AgentType.EDITOR:
            return EditorAgent(llm=self.llm)
        return None

    def execute(
        self,
        plan: List[AgentType],
        input_data: AgentInput,
    ) -> Dict[str, AgentOutput]:
        results: Dict[str, AgentOutput] = {}

        current_input = input_data

        for step in plan:
            agent = self._get_agent(step)
            if not agent:
                continue

            output = agent.run(current_input)
            results[step.value] = output

            # pass result to next agent
            current_input = AgentInput(
                query=input_data.query,
                data=output.result,
                metadata={"previous_step": step.value},
            )

        return results