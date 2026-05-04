# app/models/domain/invoice.py

from pydantic import BaseModel, Field
from typing import Optional
from datetime import date

from app.models.enums import Currency, InvoiceStatus


class Invoice(BaseModel):
    id: str = Field(..., description="Unique invoice ID")
    vendor: Optional[str] = Field(None, description="Vendor name")
    amount: float = Field(..., description="Invoice amount")
    currency: Currency = Currency.INR

    issue_date: Optional[date] = None
    due_date: Optional[date] = None

    status: InvoiceStatus = InvoiceStatus.UNPAID
    description: Optional[str] = None

    class Config:
        from_attributes = True