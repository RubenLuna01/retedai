from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field


class Recommendation(BaseModel):
    step: int = Field(ge=1)
    text: str = Field(min_length=1)


class AnalysisResult(BaseModel):
    """What a model run must produce before it is returned to the caller."""

    causes: list[str] = Field(min_length=1)
    recommendations: list[Recommendation] = Field(min_length=1)


class AnalysisResponse(AnalysisResult):
    """One analysis run; fields mirror the ai_svc.analyses columns (SCRUM-22)."""

    case_id: UUID
    sources: list[str]
    source_model: str
    generated_at: datetime
