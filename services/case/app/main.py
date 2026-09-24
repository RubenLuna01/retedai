from typing import Literal

from fastapi import Depends, FastAPI, HTTPException, Response, status
from pydantic import BaseModel, ConfigDict, Field

from .db import repository
from .deps import CurrentUser, get_current_user
from .events import emit_case_created
from .models import Case
from .schemas import ApproveCaseRequest

app = FastAPI(title="reTedAI Case Service", version="0.2.0")


class CreateCasePayload(BaseModel):
    """Client-owned fields from SCRUM-60's case_svc.cases table."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    title: str = Field(min_length=3, max_length=160)
    description: str = Field(min_length=10, max_length=5000)
    priority: Literal["low", "medium", "high", "critical"]


@app.get("/")
def root() -> dict[str, str]:
    return {"service": "case"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "case"}


@app.get("/cases", response_model=list[Case])
def list_cases() -> list[Case]:
    return repository.list()


@app.post(
    "/cases",
    response_model=Case,
    status_code=status.HTTP_201_CREATED,
    summary="Create a support case",
    response_description="The newly created and persisted support case",
    responses={
        422: {"description": "Required case information is missing or invalid"}
    },
)
def create_case(
    payload: CreateCasePayload,
    response: Response,
    user: CurrentUser = Depends(get_current_user),
) -> Case:
    """Create a validated case and return its generated identifier."""
    item = repository.create(payload, user)
    emit_case_created(item)
    response.headers["Location"] = f"/cases/{item.id}"
    return item


@app.get("/cases/{case_id}", response_model=Case)
def get_case(case_id: str) -> Case:
    item = repository.get(case_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Case not found")
    return item


@app.post("/cases/{case_id}/approve", response_model=Case)
def approve_case(
    case_id: str,
    payload: ApproveCaseRequest,
    user: CurrentUser = Depends(get_current_user),
) -> Case:
    if user.role not in {"approver", "admin"}:
        raise HTTPException(status_code=403, detail="Approver role required")
    item = repository.approve(case_id, payload, user)
    if item is None:
        raise HTTPException(status_code=404, detail="Case not found")
    return item
