# app/services/finance/cashflow.py

from typing import List

from app.models.domain import Transaction
from app.models.enums import TransactionType


def calculate_total_income(transactions: List[Transaction]) -> float:
    """Sum of all credit transactions."""
    return sum(
        txn.amount for txn in transactions if txn.type == TransactionType.CREDIT
    )


def calculate_total_expense(transactions: List[Transaction]) -> float:
    """Sum of all debit transactions."""
    return sum(
        txn.amount for txn in transactions if txn.type == TransactionType.DEBIT
    )


def calculate_net_cashflow(transactions: List[Transaction]) -> float:
    """Net cashflow = income - expense."""
    income = calculate_total_income(transactions)
    expense = calculate_total_expense(transactions)
    return income - expense