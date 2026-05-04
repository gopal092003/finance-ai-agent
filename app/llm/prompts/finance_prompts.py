# app/llm/prompts/finance_prompts.py

def build_finance_prompt(data: str) -> str:
    return f"""
You are a finance analyst.

Given the following data:
{data}

Analyze:
- Cashflow
- Expenses
- Risks
- Overdue invoices

Return structured insights.
"""