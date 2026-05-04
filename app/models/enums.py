# app/models/enums.py

from enum import Enum


class Currency(str, Enum):
    USD = "USD"
    EUR = "EUR"
    INR = "INR"


class InvoiceStatus(str, Enum):
    PAID = "paid"
    UNPAID = "unpaid"
    OVERDUE = "overdue"


class TransactionType(str, Enum):
    CREDIT = "credit"
    DEBIT = "debit"


class ReportType(str, Enum):
    SUMMARY = "summary"
    DETAILED = "detailed"