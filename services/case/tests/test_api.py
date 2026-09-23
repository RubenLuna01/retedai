import os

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


@database_required
def test_create_get_and_approve_case() -> None:
    created = client.post(
        "/cases",
        json={"title": "Database latency", "summary": "Checkout queries exceed two seconds."},
    )
    assert created.status_code == 201
    case_id = created.json()["id"]

    assert client.get(f"/cases/{case_id}").status_code == 200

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
            "summary": "This case must remain available after the repository is recreated.",
        },
    )
    assert created.status_code == 201
    case_id = created.json()["id"]

    psycopg = pytest.importorskip("psycopg")
    with psycopg.connect(os.environ["DATABASE_URL"]) as connection:
        row = connection.execute(
            """
            SELECT id::text, title, summary, status
            FROM case_svc.cases
            WHERE id = %s
            """,
            (case_id,),
        ).fetchone()

    assert row == (
        case_id,
        "Persisted database case",
        "This case must remain available after the repository is recreated.",
        "open",
    )
