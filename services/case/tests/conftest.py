"""Shared fixtures for the case service tests (SCRUM-61, User Story 1).

Every fixture here exists to keep one test from seeing another test's data.
``app/main.py`` binds the repository singleton with ``from .db import repository``,
so the patch target is ``app.main.repository``.
"""

import pytest
from fastapi.testclient import TestClient

from app import main
from fakes import MemoryCaseRepository


@pytest.fixture
def repo(monkeypatch) -> MemoryCaseRepository:
    """A fresh, empty in-memory repository per test so cases never leak between tests."""
    fresh = MemoryCaseRepository()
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
    """A case that satisfies every rule in the create-case contract."""
    return {
        "title": "VPN disconnects every 10 minutes",
        "description": "Remote staff lose VPN on home Wi-Fi since Monday's client update.",
        "priority": "high",
    }
