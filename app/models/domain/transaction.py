# app/models/domain/transaction.py

from pydantic import BaseModel, Field
from typing import Optional
from datetime import date

from app.models.enums import Currency, TransactionType


class Transaction(BaseModel):
    id: str = Field(..., description="Unique transaction ID")
    amount: float = Field(..., description="Transaction amount")
    currency: Currency = Currency.INR

    type: TransactionType = Field(..., description="Credit or debit")
    date: Optional[date] = None

    category: Optional[str] = None
    description: Optional[str] = None
    reference: Optional[str] = None

    class Config:
        from_attributes = True