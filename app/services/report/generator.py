# app/services/report/generator.py

import uuid
from typing import List

from app.models.domain import (
    Transaction,
    Invoice,
    Report,
    FinancialSummary,
    ActionItem,
)
from app.services.finance.metrics import build_financial_summary


def _generate_insights(summary: FinancialSummary) -> List[str]:
    """Generate simple insights based on financial summary."""
    insights: List[str] = []

    if summary.net_cashflow < 0:
        insights.append("Negative cashflow detected. Expenses exceed income.")

    if summary.overdue_amount > 0:
        insights.append("There are overdue invoices requiring attention.")

    if summary.total_income == 0:
        insights.append("No income recorded for the selected period.")

    return insights


def _generate_actions(summary: FinancialSummary) -> List[ActionItem]:
    """Generate actionable recommendations."""
    actions: List[ActionItem] = []

    if summary.overdue_amount > 0:
        actions.append(
            ActionItem(
                message="Follow up on overdue invoices.",
                priority="high",
            )
        )

    if summary.net_cashflow < 0:
        actions.append(
            ActionItem(
                message="Review expenses and reduce unnecessary costs.",
                priority="medium",
            )
        )

    return actions


def generate_report(
    transactions: List[Transaction],
    invoices: List[Invoice],
    report_type: str = "summary",
    include_insights: bool = True,
    include_actions: bool = True,
) -> Report:
    """
    Generate a financial report.
    """

    summary_dict = build_financial_summary(transactions, invoices)
    summary = FinancialSummary(
        total_income=summary_dict.get("total_income", 0.0),
        total_expense=summary_dict.get("total_expense", 0.0),
        net_cashflow=summary_dict.get("net_cashflow", 0.0),
        overdue_amount=summary_dict.get("overdue_amount", 0.0),
    )

    insights = _generate_insights(summary) if include_insights else []
    actions = _generate_actions(summary) if include_actions else []

    return Report(
        id=str(uuid.uuid4()),
        type=report_type,
        summary=summary,
        insights=insights,
        actions=actions,
    )