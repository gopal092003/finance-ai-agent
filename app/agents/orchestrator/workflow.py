# app/agents/orchestrator/workflow.py

from typing import Dict, Any

from app.schemas.internal import AgentInput
from app.agents.orchestrator.planner import Planner
from app.agents.orchestrator.executor import Executor


class AgentWorkflow:
    """
    High-level workflow:
    Plan → Execute → Return final result
    """

    def __init__(self, llm=None):
        self.planner = Planner()
        self.executor = Executor(llm=llm)

    def run(
        self,
        query: str = "",
        use_rag: bool = True,
    ) -> Dict[str, Any]:
        input_data = AgentInput(query=query)

        plan = self.planner.plan(query=query, use_rag=use_rag)

        results = self.executor.execute(plan, input_data)

        # final output = editor result if exists
        final_output = results.get("editor")

        return {
            "plan": [step.value for step in plan],
            "results": results,
            "final": final_output.result if final_output else {},
        }