"""Shared fixtures for the case service tests (SCRUM-61, User Story 1).

Every fixture here exists to keep one test from seeing another test's data.
``app/db.py`` exposes a module-level ``repository`` singleton and ``app/main.py``
binds it with ``from .db import repository``, so the patch target is
``app.main.repository`` and not ``app.db.repository``.
"""

import pytest
from fastapi.testclient import TestClient

from app import main
from app.db import CaseRepository


@pytest.fixture
def repo(monkeypatch) -> CaseRepository:
    """A fresh, empty repository per test so cases never leak between tests."""
    fresh = CaseRepository()
    monkeypatch.setattr(main, "repository", fresh)
    return fresh


@pytest.fixture
def events(monkeypatch) -> list:
    """Collects every case handed to emit_case_created instead of logging it."""
    sent: list = []
    monkeypatch.setattr(main, "emit_case_created", sent.append)
    return sent


@pytest.fixture
def client(repo, events) -> TestClient:
    """A test client bound to the fresh repository and the event spy."""
    return TestClient(main.app)


@pytest.fixture
def valid_payload() -> dict:
    """A case that satisfies every rule in the acceptance criteria.

    priority, category and requester_name are not in CreateCaseRequest yet.
    Pydantic drops unknown fields by default, so this payload is accepted today
    and stays correct once SCRUM-59 adds them.
    """
    return {
        "title": "VPN disconnects every 10 minutes",
        "summary": "Remote staff lose VPN on home Wi-Fi since Monday's client update.",
        "priority": "high",
        "category": "network",
        "requester_name": "Jane Doe",
    }
