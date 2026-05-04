# app/api/v1/endpoints/analysis.py

from fastapi import APIRouter, Depends

from app.schemas.api import AnalysisRequest, AnalysisResponse
from app.agents.orchestrator import AgentWorkflow
from app.api.v1.deps import get_llm

router = APIRouter()


@router.post("/analyze", response_model=AnalysisResponse)
def analyze(
    request: AnalysisRequest,
    llm=Depends(get_llm),
):
    workflow = AgentWorkflow(llm=llm)

    result = workflow.run(
        query=request.query or "",
        use_rag=request.use_rag,
    )

    return AnalysisResponse(
        success=True,
        result=result,
        confidence="high",
    )