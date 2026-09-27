from typing import Annotated, Literal
from uuid import UUID, uuid4

from fastapi import Depends, FastAPI, HTTPException, Query, Response, status
from pydantic import BaseModel, ConfigDict, Field, model_validator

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


class UpdateCasePayload(BaseModel):
    """Fields that may be changed on an existing support case."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    title: str | None = Field(default=None, min_length=3, max_length=160)
    description: str | None = Field(default=None, min_length=10, max_length=5000)
    priority: Literal["low", "medium", "high", "critical"] | None = None
    status: str | None = Field(default=None, min_length=1, max_length=32)

    @model_validator(mode="after")
    def validate_changes(self) -> "UpdateCasePayload":
        if not self.model_fields_set:
            raise ValueError("At least one case field must be provided")

        null_fields = [
            field for field in self.model_fields_set if getattr(self, field) is None
        ]
        if null_fields:
            raise ValueError(f"Fields cannot be null: {', '.join(sorted(null_fields))}")
        return self


def parse_case_id(case_id: str) -> UUID:
    try:
        return UUID(case_id)
    except ValueError as error:
        raise HTTPException(status_code=404, detail="Case not found") from error


@app.get("/")
def root() -> dict[str, str]:
    return {"service": "case"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "case"}


@app.get(
    "/cases",
    response_model=list[Case],
    summary="List support cases",
    response_description="Support cases matching the requested filters",
)
def list_cases(
    status: Annotated[
        str | None,
        Query(
            min_length=1,
            max_length=32,
            description="Only return cases with this status",
        ),
    ] = None,
    priority: Annotated[
        Literal["low", "medium", "high", "critical"] | None,
        Query(description="Only return cases with this priority"),
    ] = None,
) -> list[Case]:
    """Return support cases, optionally filtered by status and priority."""
    cases = repository.list()
    return [
        item
        for item in cases
        if (status is None or item.status == status)
        and (priority is None or getattr(item, "priority", None) == priority)
    ]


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


@app.patch(
    "/cases/{case_id}",
    response_model=Case,
    summary="Update a support case",
    response_description="The updated support case",
    responses={
        404: {"description": "Case not found"},
        422: {"description": "Submitted case information is invalid"},
    },
)
def update_case(
    case_id: str,
    payload: UpdateCasePayload,
    user: CurrentUser = Depends(get_current_user),
) -> Case:
    """Validate and persist changes to an existing support case."""
    parsed_case_id = parse_case_id(case_id)
    changes = payload.model_dump(exclude_unset=True)
    assignments = ", ".join(f"{column} = %s" for column in changes)
    parameters = (*changes.values(), parsed_case_id)

    with repository._get_pool().connection() as connection:
        with connection.transaction():
            updated = connection.execute(
                f"""
                UPDATE case_svc.cases
                SET {assignments}, updated_at = NOW()
                WHERE id = %s
                RETURNING id
                """,
                parameters,
            ).fetchone()
            if updated is None:
                raise HTTPException(status_code=404, detail="Case not found")

            changed_fields = ", ".join(sorted(changes))
            connection.execute(
                """
                INSERT INTO case_svc.case_actions (id, case_id, action, actor)
                VALUES (%s, %s, %s, %s)
                """,
                (
                    uuid4(),
                    parsed_case_id,
                    f"case.updated: {changed_fields}",
                    user.id,
                ),
            )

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
