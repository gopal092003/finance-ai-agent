# app/agents/research/research_agent.py

from typing import List

from app.agents.base import BaseAgent
from app.schemas.internal import AgentInput, AgentOutput
from app.rag.pipeline import query_rag
from app.llm.prompts import build_research_prompt


class ResearchAgent(BaseAgent):
    """
    Research Agent:
    - Retrieves relevant documents using RAG
    - Optionally summarizes using LLM
    """

    def execute(self, input_data: AgentInput) -> AgentOutput:
        query = input_data.query or ""

        rag_result = query_rag(query)
        context_docs: List[str] = rag_result.get("context", [])

        context_text = "\n".join(context_docs)

        llm_output = ""
        if self.llm:
            prompt = build_research_prompt(query, context_text)
            llm_output = self.call_llm(prompt)

        return AgentOutput(
            result={
                "query": query,
                "context": context_docs,
                "summary": llm_output,
            },
            logs=["RAG retrieval completed", "LLM summarization completed"],
            confidence="medium" if context_docs else "low",
        )