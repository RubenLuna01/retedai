import os
from uuid import UUID

import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

database_required = pytest.mark.skipif(
    not os.environ.get("DATABASE_URL"),
    reason="DATABASE_URL is required for PostgreSQL integration tests",
)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "case"}


@pytest.mark.parametrize("missing_field", ["title", "description", "priority"])
def test_create_case_rejects_missing_required_fields(missing_field: str) -> None:
    payload = {
        "title": "Database latency",
        "description": "Checkout queries exceed two seconds.",
        "priority": "high",
    }
    payload.pop(missing_field)

    response = client.post("/cases", json=payload)

    assert response.status_code == 422


@database_required
def test_create_get_and_approve_case() -> None:
    created = client.post(
        "/cases",
        json={
            "title": "Database latency",
            "description": "Checkout queries exceed two seconds.",
            "priority": "high",
        },
    )
    assert created.status_code == 201
    created_case = created.json()
    case_id = created_case["id"]
    UUID(case_id)
    assert created_case["title"] == "Database latency"
    assert created_case["description"] == "Checkout queries exceed two seconds."
    assert created_case["priority"] == "high"

    retrieved = client.get(f"/cases/{case_id}")
    assert retrieved.status_code == 200
    assert retrieved.json() == created_case

    forbidden = client.post(f"/cases/{case_id}/approve", json={"note": "looks good"})
    assert forbidden.status_code == 403

    approved = client.post(
        f"/cases/{case_id}/approve",
        json={"note": "Validated"},
        headers={"x-user-id": "reviewer", "x-user-role": "approver"},
    )
    assert approved.status_code == 200
    assert approved.json()["status"] == "approved"


@database_required
def test_create_case_is_persisted_in_postgresql() -> None:
    created = client.post(
        "/cases",
        json={
            "title": "Persisted database case",
            "description": "This case must remain available after the repository is recreated.",
            "priority": "medium",
        },
    )
    assert created.status_code == 201
    case_id = created.json()["id"]

    psycopg = pytest.importorskip("psycopg")
    with psycopg.connect(os.environ["DATABASE_URL"]) as connection:
        row = connection.execute(
            """
            SELECT id::text, title, description, priority, status
            FROM case_svc.cases
            WHERE id = %s
            """,
            (case_id,),
        ).fetchone()

    assert row == (
        case_id,
        "Persisted database case",
        "This case must remain available after the repository is recreated.",
        "medium",
        "open",
    )
