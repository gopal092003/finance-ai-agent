# app/utils/guardrails/validation.py

from typing import Dict, Any, List


def validate_required_fields(data: Dict[str, Any], required_fields: List[str]) -> bool:
    """Check if required fields exist."""
    if not isinstance(data, dict):
        return False

    for field in required_fields:
        if field not in data:
            return False

    return True


def validate_numeric(value: Any) -> bool:
    """Check if value is numeric."""
    try:
        float(value)
        return True
    except (TypeError, ValueError):
        return False


def validate_non_empty_string(value: Any) -> bool:
    """Check if string is non-empty."""
    return isinstance(value, str) and bool(value.strip())


def validate_financial_record(record: Dict[str, Any]) -> bool:
    """
    Basic validation for financial records.
    Expected fields: amount, date (optional), description (optional)
    """
    if not isinstance(record, dict):
        return False

    if "amount" not in record:
        return False

    return validate_numeric(record["amount"])