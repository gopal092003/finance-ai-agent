# app/services/finance/metrics.py

from typing import List

from app.models.domain import Transaction, Invoice
from app.services.finance.cashflow import (
    calculate_total_income,
    calculate_total_expense,
    calculate_net_cashflow,
)
from app.services.finance.invoice_analysis import (
    calculate_overdue_amount,
    calculate_total_outstanding,
)


def build_financial_summary(
    transactions: List[Transaction],
    invoices: List[Invoice],
) -> dict:
    """
    Build a financial summary dictionary.
    Compatible with FinancialSummary model.
    """

    total_income = calculate_total_income(transactions)
    total_expense = calculate_total_expense(transactions)
    net_cashflow = calculate_net_cashflow(transactions)
    overdue_amount = calculate_overdue_amount(invoices)

    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "net_cashflow": net_cashflow,
        "overdue_amount": overdue_amount,
        "total_outstanding": calculate_total_outstanding(invoices),
    }