# app/agents/finance/finance_agent.py

from typing import List

from app.agents.base import BaseAgent
from app.schemas.internal import AgentInput, AgentOutput
from app.models.domain import Transaction, Invoice
from app.services.data import load_transactions, load_invoices
from app.services.finance import build_financial_summary
from app.llm.prompts import build_finance_prompt


class FinanceAgent(BaseAgent):
    """
    Finance Agent:
    - Loads financial data
    - Computes metrics
    - Optionally enhances with LLM insights
    """

    def execute(self, input_data: AgentInput) -> AgentOutput:
        transactions: List[Transaction] = load_transactions()
        invoices: List[Invoice] = load_invoices()

        summary = build_financial_summary(transactions, invoices)

        llm_output = ""
        if self.llm:
            prompt = build_finance_prompt(str(summary))
            llm_output = self.call_llm(prompt)

        return AgentOutput(
            result={
                "summary": summary,
                "llm_analysis": llm_output,
            },
            logs=["Financial data loaded", "Metrics calculated"],
            confidence="high" if transactions or invoices else "low",
        )