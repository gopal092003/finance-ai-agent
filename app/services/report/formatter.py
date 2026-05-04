# app/services/report/formatter.py

from typing import Dict, Any


def format_currency(value: float) -> str:
    """Format numeric value as currency string."""
    return f"{value:,.2f}"


def format_summary(summary: Dict[str, Any]) -> Dict[str, Any]:
    """
    Format financial summary for output.
    Keeps structure intact, only formats values.
    """
    return {
        "total_income": format_currency(summary.get("total_income", 0.0)),
        "total_expense": format_currency(summary.get("total_expense", 0.0)),
        "net_cashflow": format_currency(summary.get("net_cashflow", 0.0)),
        "overdue_amount": format_currency(summary.get("overdue_amount", 0.0)),
    }


def format_report_output(report_dict: Dict[str, Any]) -> Dict[str, Any]:
    """
    Final formatting layer before API response.
    """
    if "summary" in report_dict and isinstance(report_dict["summary"], dict):
        report_dict["summary"] = format_summary(report_dict["summary"])

    return report_dict