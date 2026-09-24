from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "case"}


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


<<<<<<< HEAD
<<<<<<< HEAD
=======
>>>>>>> SCRUM-29-task---4-implement-the-react-case
def test_list_engineers_and_assign_case() -> None:
    created = client.post(
        "/cases",
        json={"title": "Queue backlog", "summary": "The support queue is growing quickly."},
    )
    case_id = created.json()["id"]

    engineers = client.get("/engineers")
    assert engineers.status_code == 200
    engineer = engineers.json()[0]

    assigned = client.post(
        f"/cases/{case_id}/assignment",
        json={"engineer_id": engineer["id"]},
        headers={"x-user-id": "dispatcher", "x-user-role": "agent"},
    )
    assert assigned.status_code == 200
    assert assigned.json()["assigned_engineer"]["id"] == engineer["id"]


def test_assignment_rejects_unknown_engineer() -> None:
    created = client.post(
        "/cases",
        json={"title": "Unknown owner", "summary": "This assignment should not be accepted."},
    )
    response = client.post(
        f"/cases/{created.json()['id']}/assignment",
        json={"engineer_id": "missing-engineer"},
        headers={"x-user-id": "dispatcher", "x-user-role": "agent"},
    )
    assert response.status_code == 404
<<<<<<< HEAD
=======
def test_update_case() -> None:
    created = client.post(
        "/cases",
        json={"title": "Original title", "summary": "The original case summary is detailed."},
    )
    case_id = created.json()["id"]

    updated = client.patch(
        f"/cases/{case_id}",
        json={
            "title": "Updated title",
            "summary": "The updated case summary has enough detail.",
            "priority": "high",
            "status": "resolved",
        },
        headers={"x-user-id": "editor", "x-user-role": "agent"},
    )
    assert updated.status_code == 200
    assert updated.json()["title"] == "Updated title"
    assert updated.json()["priority"] == "high"
    assert updated.json()["status"] == "resolved"


def test_update_case_validates_fields() -> None:
    created = client.post(
        "/cases",
        json={"title": "Validation case", "summary": "This summary is long enough."},
    )
    response = client.patch(
        f"/cases/{created.json()['id']}",
        json={"title": "x", "summary": "short", "priority": "critical", "status": "pending"},
        headers={"x-user-id": "editor", "x-user-role": "agent"},
    )
    assert response.status_code == 422
>>>>>>> SCRUM-20-task---4-implement-the-react-case-update
=======
>>>>>>> SCRUM-29-task---4-implement-the-react-case
