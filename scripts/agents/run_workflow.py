# scripts/agents/run_workflow.py

from app.agents.orchestrator import AgentWorkflow
from app.llm.providers import GroqLLM, OllamaLLM
from app.config import get_settings


def get_llm():
    settings = get_settings()

    if settings.GROQ_API_KEY:
        try:
            return GroqLLM()
        except Exception:
            pass

    return OllamaLLM()


def main():
    llm = get_llm()

    workflow = AgentWorkflow(llm=llm)

    query = "Analyze financial health and highlight risks"

    result = workflow.run(query=query, use_rag=True)

    print("\n=== WORKFLOW RESULT ===\n")
    print(result)


if __name__ == "__main__":
    main()