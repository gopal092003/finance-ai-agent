# app/llm/prompts/editor_prompts.py

def build_editor_prompt(content: str) -> str:
    return f"""
You are a financial report editor.

Content:
{content}

Rewrite into a clean, professional financial report.
"""