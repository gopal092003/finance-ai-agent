# app/agents/editor/editor_agent.py

from app.agents.base import BaseAgent
from app.schemas.internal import AgentInput, AgentOutput
from app.services.report import generate_report, format_report_output
from app.models.domain import Transaction, Invoice
from app.services.data import load_transactions, load_invoices
from app.llm.prompts import build_editor_prompt


class EditorAgent(BaseAgent):
    """
    Editor Agent:
    - Generates structured report
    - Formats output
    - Optionally refines with LLM
    """

    def execute(self, input_data: AgentInput) -> AgentOutput:
        transactions = load_transactions()
        invoices = load_invoices()

        report = generate_report(
            transactions=transactions,
            invoices=invoices,
        )

        report_dict = report.model_dump()
        formatted_report = format_report_output(report_dict)

        llm_output = ""
        if self.llm:
            prompt = build_editor_prompt(str(formatted_report))
            llm_output = self.call_llm(prompt)

        return AgentOutput(
            result={
                "report": formatted_report,
                "refined_report": llm_output,
            },
            logs=["Report generated", "Report formatted"],
            confidence="high",
        )