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


@pytest.mark.integration
@database_required
def test_list_engineers_and_assign_case() -> None:
    created = client.post(
        "/cases",
        json={"title": "Queue backlog", "description": "The support queue is growing quickly.", "priority": "high"},
    )
    assert created.status_code == 201
    case_id = created.json()["id"]

    engineers = client.get("/engineers")
    assert engineers.status_code == 200
    engineer = engineers.json()[0]

    assigned = client.post(
        f"/cases/{case_id}/assignment",
        json={"engineer_id": engineer["id"]},
        headers={"x-user-id": "dispatcher", "x-user-role": "analyst"},
    )
    assert assigned.status_code == 200
    assert assigned.json()["assigned_engineer"]["id"] == engineer["id"]
    retrieved = client.get(f"/cases/{case_id}")
    assert retrieved.json()["assigned_engineer"]["id"] == engineer["id"]


def test_assignment_rejects_unknown_engineer() -> None:
    response = client.post(
        "/cases/00000000-0000-0000-0000-000000000001/assignment",
        json={"engineer_id": "missing-engineer"},
        headers={"x-user-id": "dispatcher", "x-user-role": "analyst"},
    )
    assert response.status_code == 404


def test_list_engineers() -> None:
    response = client.get("/engineers")
    assert response.status_code == 200
    assert len(response.json()) == 3


@pytest.mark.parametrize("endpoint,payload", [
    ("assign", {"engineer_id": "maya-chen"}),
    ("assignment", {"assignee_id": "maya-chen"}),
    ("assignment", {"engineer_id": "   "}),
])
def test_assignment_request_contracts(endpoint, payload) -> None:
    response = client.post(f"/cases/invalid-id/{endpoint}", json=payload)
    assert response.status_code == 422


def test_assignment_rejects_invalid_case_id() -> None:
    response = client.post("/cases/invalid-id/assignment", json={"engineer_id": "maya-chen"})
    assert response.status_code == 404


@pytest.mark.parametrize("case_exists", [True, False])
def test_engineer_assignment_uses_database_transaction(monkeypatch, case_exists) -> None:
    from datetime import datetime, timezone
    from unittest.mock import MagicMock
    from app import main
    from app.db import AVAILABLE_ENGINEERS, CaseRepository
    from app.models import Case

    repository = CaseRepository()
    connection = MagicMock()
    pool = MagicMock()
    pool.connection.return_value.__enter__.return_value = connection
    monkeypatch.setattr(repository, "_get_pool", lambda: pool)
    case_id = "00000000-0000-0000-0000-000000000001"
    connection.execute.return_value.fetchone.return_value = (
        {"id": UUID(case_id)} if case_exists else None
    )
    item = Case(
        id=case_id, title="Queue backlog", description="Support queue is growing.",
        priority="high", status="open", assigned_engineer=AVAILABLE_ENGINEERS[0],
        created_at=datetime.now(timezone.utc), updated_at=datetime.now(timezone.utc),
    )
    monkeypatch.setattr(repository, "get", lambda _: item)
    monkeypatch.setattr(main, "repository", repository)

    response = client.post(
        f"/cases/{case_id}/assignment", json={"engineer_id": "maya-chen"},
        headers={"x-user-id": "dispatcher"},
    )

    assert response.status_code == (200 if case_exists else 404)
    connection.transaction.assert_called_once()
    calls = connection.execute.call_args_list
    assert calls[0].args[1] == ("maya-chen", UUID(case_id))
    if case_exists:
        assert response.json()["assigned_engineer"]["id"] == "maya-chen"
        assert calls[1].args[1][1:] == (
            UUID(case_id), "case.assigned: Maya Chen", "dispatcher"
        )
    else:
        assert len(calls) == 1


@pytest.mark.integration
@database_required
def test_update_case() -> None:
    created = client.post(
        "/cases",
        json={"title": "Original title", "description": "The original case description is detailed.", "priority": "medium"},
    )
    case_id = created.json()["id"]

    updated = client.patch(
        f"/cases/{case_id}",
        json={
            "title": "Updated title",
            "description": "The updated case description has enough detail.",
            "priority": "high",
            "status": "resolved",
        },
        headers={"x-user-id": "editor", "x-user-role": "analyst"},
    )
    assert updated.status_code == 200
    assert updated.json()["title"] == "Updated title"
    assert updated.json()["priority"] == "high"
    assert updated.json()["status"] == "resolved"


@pytest.mark.parametrize("payload", [
    {}, {"title": "x"}, {"description": "short"}, {"priority": "urgent"},
    {"title": None}, {"summary": "Old field must not be accepted."},
])
def test_update_case_validates_fields(payload) -> None:
    response = client.patch(
        "/cases/00000000-0000-0000-0000-000000000001", json=payload,
        headers={"x-user-id": "editor", "x-user-role": "analyst"},
    )
    assert response.status_code == 422


@pytest.mark.parametrize("case_exists", [True, False])
def test_update_case_transaction_and_audit(monkeypatch, case_exists) -> None:
    from datetime import datetime, timezone
    from unittest.mock import MagicMock
    from app import main
    from app.db import AVAILABLE_ENGINEERS, CaseRepository
    from app.models import Case

    repository = CaseRepository()
    connection = MagicMock()
    pool = MagicMock()
    pool.connection.return_value.__enter__.return_value = connection
    monkeypatch.setattr(repository, "_get_pool", lambda: pool)
    case_id = "00000000-0000-0000-0000-000000000001"
    connection.execute.return_value.fetchone.return_value = (
        {"id": UUID(case_id)} if case_exists else None
    )
    item = Case(
        id=case_id, title="Updated title", description="Existing description stays.",
        priority="critical", status="open", assigned_engineer=AVAILABLE_ENGINEERS[0],
        created_at=datetime.now(timezone.utc), updated_at=datetime.now(timezone.utc),
    )
    monkeypatch.setattr(repository, "get", lambda _: item)
    monkeypatch.setattr(main, "repository", repository)
    response = client.patch(
        f"/cases/{case_id}", json={"title": "Updated title", "priority": "critical"},
        headers={"x-user-id": "editor"},
    )
    assert response.status_code == (200 if case_exists else 404)
    connection.transaction.assert_called_once()
    calls = connection.execute.call_args_list
    assert calls[0].args[1] == ("Updated title", "critical", UUID(case_id))
    assert "description =" not in calls[0].args[0]
    assert "assigned_to =" not in calls[0].args[0]
    if case_exists:
        assert response.json()["assigned_engineer"]["id"] == "maya-chen"
        assert calls[1].args[1][1:] == (
            UUID(case_id), "case.updated: priority, title", "editor"
        )
    else:
        assert len(calls) == 1
