import logging
from uuid import UUID

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from .case_client import CaseNotFound, CaseServiceUnavailable
from .llm import AnalysisProviderError
from .rag import analyze_case, diagnose
from .schemas import AnalysisResponse

logger = logging.getLogger(__name__)

app = FastAPI(title="reTedAI AI Service", version="0.3.0")


class DiagnoseRequest(BaseModel):
    case_id: str
    question: str = Field(min_length=5, max_length=5000)


class DiagnoseResponse(BaseModel):
    case_id: str
    diagnosis: str
    sources: list[str]


@app.get("/")
def root() -> dict[str, str]:
    return {"service": "ai"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "ai"}


@app.post("/diagnose", response_model=DiagnoseResponse)
async def create_diagnosis(payload: DiagnoseRequest) -> DiagnoseResponse:
    diagnosis, sources = await diagnose(payload.question)
    return DiagnoseResponse(
        case_id=payload.case_id,
        diagnosis=diagnosis,
        sources=sources,
    )


@app.post(
    "/cases/{case_id}/analyze",
    response_model=AnalysisResponse,
    summary="Analyze a support case with AI",
    response_description="Possible causes and numbered troubleshooting steps",
    responses={
        404: {"description": "Case not found"},
        502: {"description": "The AI provider failed or returned an invalid analysis"},
        503: {"description": "The Case service is unavailable"},
    },
)
async def create_case_analysis(case_id: str) -> AnalysisResponse:
    """Read the case, gather knowledge context, and return a structured analysis."""
    try:
        parsed_case_id = UUID(case_id)
    except ValueError as error:
        raise HTTPException(status_code=404, detail="Case not found") from error

    try:
        return await analyze_case(parsed_case_id)
    except CaseNotFound as error:
        raise HTTPException(status_code=404, detail="Case not found") from error
    except CaseServiceUnavailable as error:
        logger.warning("Case service unavailable for case %s: %s", parsed_case_id, error)
        raise HTTPException(status_code=503, detail="Case service is unavailable") from error
    except AnalysisProviderError as error:
        logger.warning("AI analysis failed for case %s: %s", parsed_case_id, error)
        raise HTTPException(
            status_code=502, detail="AI analysis is currently unavailable"
        ) from error
