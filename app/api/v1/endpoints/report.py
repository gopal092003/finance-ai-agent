# app/api/v1/endpoints/report.py

from fastapi import APIRouter

from app.schemas.api import ReportRequest, ReportResponse
from app.services.data import load_transactions, load_invoices
from app.services.report import generate_report, format_report_output

router = APIRouter()


@router.post("/report", response_model=ReportResponse)
def generate_financial_report(request: ReportRequest):
    transactions = load_transactions()
    invoices = load_invoices()

    report = generate_report(
        transactions=transactions,
        invoices=invoices,
        report_type=request.report_type,
        include_insights=request.include_insights,
        include_actions=request.include_actions,
    )

    formatted = format_report_output(report.model_dump())

    return ReportResponse(
        success=True,
        report=formatted,
    )