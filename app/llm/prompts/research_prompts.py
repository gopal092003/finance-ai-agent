# app/llm/prompts/research_prompts.py

def build_research_prompt(query: str, context: str) -> str:
    return f"""
You are a financial data research assistant.

User Query:
{query}

Context:
{context}

Extract relevant financial data and summarize key points.
"""