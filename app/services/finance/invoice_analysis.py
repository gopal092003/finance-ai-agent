# app/services/finance/invoice_analysis.py

from typing import List

from app.models.domain import Invoice
from app.models.enums import InvoiceStatus


def get_overdue_invoices(invoices: List[Invoice]) -> List[Invoice]:
    """Return all overdue invoices."""
    return [inv for inv in invoices if inv.status == InvoiceStatus.OVERDUE]


def get_unpaid_invoices(invoices: List[Invoice]) -> List[Invoice]:
    """Return unpaid + overdue invoices."""
    return [
        inv
        for inv in invoices
        if inv.status in [InvoiceStatus.UNPAID, InvoiceStatus.OVERDUE]
    ]


def calculate_total_outstanding(invoices: List[Invoice]) -> float:
    """Total unpaid + overdue invoice amount."""
    return sum(
        inv.amount
        for inv in invoices
        if inv.status in [InvoiceStatus.UNPAID, InvoiceStatus.OVERDUE]
    )


def calculate_overdue_amount(invoices: List[Invoice]) -> float:
    """Total overdue invoice amount."""
    return sum(
        inv.amount for inv in invoices if inv.status == InvoiceStatus.OVERDUE
    )