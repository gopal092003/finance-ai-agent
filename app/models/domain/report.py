# app/models/domain/report.py

from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

from app.models.enums import ReportType


class FinancialSummary(BaseModel):
    total_income: float = 0.0
    total_expense: float = 0.0
    net_cashflow: float = 0.0
    overdue_amount: float = 0.0


class ActionItem(BaseModel):
    message: str
    priority: Optional[str] = "medium"


class Report(BaseModel):
    id: str = Field(..., description="Unique report ID")
    created_at: datetime = Field(default_factory=datetime.utcnow)

    type: ReportType = ReportType.SUMMARY
    summary: FinancialSummary

    insights: Optional[List[str]] = []
    actions: Optional[List[ActionItem]] = []

    class Config:
        from_attributes = True