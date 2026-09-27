"""Persistence tests for User Story 1 (SCRUM-6), written for SCRUM-61.

Two acceptance criteria are checked at the storage layer:

AC3  Creating a case generates a unique case ID.
AC4  The case is stored and can be retrieved afterwards.

These test the repository *interface*, not SQL, so the same cases run against
every implementation:

- memory:   today's in-memory CaseRepository. Always runs.
- postgres: Smith's repository (SCRUM-60). Runs only when TEST_DATABASE_URL is
  set and app/pg_repository.py exists; otherwise it skips. CLAUDE.md forbids
  tests that need a live PostgreSQL unless they are marked as integration.
"""

import os
import time
from uuid import uuid4

import pytest

from app.db import CaseRepository
from app.deps import CurrentUser
from app.schemas import CreateCaseRequest

USER = CurrentUser(id="tester", role="analyst")

# Agree these with Smith before he writes SCRUM-60. Renaming is cheap now and
# expensive once the tests, the service and the seed script all reference it.
PG_MODULE = "app.pg_repository"
PG_CLASS = "PostgresCaseRepository"


def memory_repo() -> CaseRepository:
    return CaseRepository()


def postgres_repo():
    url = os.getenv("TEST_DATABASE_URL")
    if not url:
        pytest.skip("set TEST_DATABASE_URL to run the PostgreSQL tests")
    module = pytest.importorskip(PG_MODULE, reason="SCRUM-60 is not merged yet")
    return getattr(module, PG_CLASS)(url)


@pytest.fixture(
    params=[
        pytest.param(memory_repo, id="memory"),
        pytest.param(postgres_repo, id="postgres", marks=pytest.mark.integration),
    ]
)
def any_repo(request):
    return request.param()


@pytest.fixture
def new_case(valid_payload) -> CreateCaseRequest:
    return CreateCaseRequest(**valid_payload)


def test_ac4_create_then_get_returns_the_same_case(any_repo, new_case):
    created = any_repo.create(new_case, USER)

    fetched = any_repo.get(created.id)

    assert fetched is not None
    assert fetched.id == created.id
    assert fetched.title == new_case.title
    assert fetched.summary == new_case.summary


def test_ac4_unknown_id_returns_none(any_repo):
    assert any_repo.get(str(uuid4())) is None


def test_ac4_new_case_is_open(any_repo, new_case):
    created = any_repo.create(new_case, USER)

    assert created.status == "open"
    assert created.actions[0].action == "case.created"
    assert created.actions[0].actor == USER.id


def test_ac3_two_creates_do_not_collide(any_repo, new_case):
    first = any_repo.create(new_case, USER)
    second = any_repo.create(new_case, USER)

    assert first.id != second.id
    assert any_repo.get(first.id) is not None
    assert any_repo.get(second.id) is not None


def test_list_returns_newest_first(any_repo, new_case):
    older = any_repo.create(new_case, USER)
    # created_at has microsecond resolution and list() sorts on it. Two creates
    # in the same microsecond tie, and a stable reverse sort would return them
    # oldest-first, so give the clock something to separate.
    time.sleep(0.01)
    newer = any_repo.create(new_case, USER)

    ids = [case.id for case in any_repo.list()]

    assert ids.index(newer.id) < ids.index(older.id)


@pytest.mark.xfail(strict=True, reason="SCRUM-59/60: the new fields are not stored yet")
def test_ac1_new_fields_are_persisted(any_repo, new_case, valid_payload):
    fetched = any_repo.get(any_repo.create(new_case, USER).id)

    for field in ("priority", "category", "requester_name"):
        assert getattr(fetched, field) == valid_payload[field]


@pytest.mark.integration
def test_ac4_case_survives_a_new_repository_instance(new_case):
    """The real proof it reached PostgreSQL: a brand-new repository still finds it."""
    created = postgres_repo().create(new_case, USER)

    assert postgres_repo().get(created.id) is not None
