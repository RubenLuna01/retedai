"""PostgreSQL integration tests for saved AI analyses."""

import asyncio
import json
import os
from datetime import datetime, timezone
from uuid import UUID, uuid4

import pytest

from app import db
from app.schemas import AnalysisResult

pytestmark = [
    pytest.mark.integration,
    pytest.mark.skipif(not os.environ.get("DATABASE_URL"), reason="DATABASE_URL is required"),
]


def test_save_analysis_persists_correct_case_id() -> None:
    case_id = UUID("12345678-1234-5678-1234-567812345678")
    result = AnalysisResult(
        causes=["A persisted integration-test cause."],
        recommendations=[{"step": 1, "text": "Verify the saved row."}],
    )

    requested_by = f"integration-{uuid4().hex}"
    psycopg = pytest.importorskip("psycopg")

    async def save_and_close_pool() -> None:
        try:
            await db.save_analysis(
                case_id,
                requested_by,
                result,
                [],
                "integration-test-model",
            )
        finally:
            if db._pool is not None:
                await db._pool.close()
                db._pool = None

    try:
        asyncio.run(save_and_close_pool())

        with psycopg.connect(os.environ["DATABASE_URL"]) as connection:
            row = connection.execute(
                "SELECT case_id FROM ai_svc.analyses "
                "WHERE requested_by = %s ORDER BY generated_at DESC LIMIT 1",
                (requested_by,),
            ).fetchone()

        assert row is not None, "No saved analysis row found"
        assert row[0] == case_id
    finally:
        with psycopg.connect(os.environ["DATABASE_URL"]) as connection:
            connection.execute(
                "DELETE FROM ai_svc.analyses WHERE requested_by = %s",
                (requested_by,),
            )


def test_save_and_retrieve_analysis_preserves_content() -> None:
    case_id = UUID("12345678-1234-5678-1234-567812345678")
    result = AnalysisResult(
        causes=["A retrievable integration-test cause."],
        recommendations=[{"step": 2, "text": "Verify the retrieved analysis."}],
    )

    requested_by = f"integration-{uuid4().hex}"
    psycopg = pytest.importorskip("psycopg")

    async def save_retrieve_and_close_pool():
        try:
            await db.save_analysis(
                case_id,
                requested_by,
                result,
                [],
                "integration-test-model",
            )
            return await db.get_latest_analysis(case_id)
        finally:
            if db._pool is not None:
                await db._pool.close()
                db._pool = None

    try:
        retrieved = asyncio.run(save_retrieve_and_close_pool())

        assert retrieved is not None
        assert retrieved.case_id == case_id
        assert retrieved.causes == result.causes
        assert [recommendation.model_dump() for recommendation in retrieved.recommendations] == [
            recommendation.model_dump() for recommendation in result.recommendations
        ]
    finally:
        with psycopg.connect(os.environ["DATABASE_URL"]) as connection:
            connection.execute(
                "DELETE FROM ai_svc.analyses WHERE requested_by = %s",
                (requested_by,),
            )


def test_save_analysis_sets_server_generated_at() -> None:
    case_id = UUID("12345678-1234-5678-1234-567812345678")
    requested_by = f"integration-{uuid4().hex}"
    old_timestamp = datetime(2000, 1, 1, tzinfo=timezone.utc)
    psycopg = pytest.importorskip("psycopg")

    try:
        with psycopg.connect(os.environ["DATABASE_URL"]) as connection:
            connection.execute(
                """
                INSERT INTO ai_svc.analyses
                    (id, case_id, requested_by, causes, recommendations, sources,
                     source_model, generated_at)
                VALUES (%s, %s, %s, %s::jsonb, %s::jsonb, %s::jsonb, %s, %s)
                """,
                (
                    uuid4(),
                    case_id,
                    requested_by,
                    json.dumps(["A timestamped integration-test cause."]),
                    json.dumps([{"step": 3, "text": "Verify the server timestamp."}]),
                    json.dumps([]),
                    "integration-test-model",
                    old_timestamp,
                ),
            )
            stored = connection.execute(
                "SELECT generated_at FROM ai_svc.analyses WHERE requested_by = %s",
                (requested_by,),
            ).fetchone()

        assert stored is not None
        assert stored[0] != old_timestamp
        assert stored[0] > old_timestamp
    finally:
        with psycopg.connect(os.environ["DATABASE_URL"]) as connection:
            connection.execute(
                "DELETE FROM ai_svc.analyses WHERE requested_by = %s",
                (requested_by,),
            )


def test_analyses_are_isolated_by_case() -> None:
    first_case_id = UUID("12345678-1234-5678-1234-567812345678")
    second_case_id = UUID("87654321-4321-8765-4321-876543218765")
    requested_by = f"integration-{uuid4().hex}"
    first_result = AnalysisResult(
        causes=["First case cause."],
        recommendations=[{"step": 1, "text": "Fix the first case."}],
    )
    second_result = AnalysisResult(
        causes=["Second case cause."],
        recommendations=[{"step": 2, "text": "Fix the second case."}],
    )
    psycopg = pytest.importorskip("psycopg")

    async def save_retrieve_and_close_pool():
        try:
            await db.save_analysis(
                first_case_id, requested_by, first_result, [], "integration-test-model"
            )
            await db.save_analysis(
                second_case_id, requested_by, second_result, [], "integration-test-model"
            )
            return (
                await db.get_latest_analysis(first_case_id),
                await db.get_latest_analysis(second_case_id),
            )
        finally:
            if db._pool is not None:
                await db._pool.close()
                db._pool = None

    try:
        first, second = asyncio.run(save_retrieve_and_close_pool())

        assert first is not None
        assert first.case_id == first_case_id
        assert first.causes == first_result.causes
        assert [item.model_dump() for item in first.recommendations] == [
            item.model_dump() for item in first_result.recommendations
        ]

        assert second is not None
        assert second.case_id == second_case_id
        assert second.causes == second_result.causes
        assert [item.model_dump() for item in second.recommendations] == [
            item.model_dump() for item in second_result.recommendations
        ]
    finally:
        with psycopg.connect(os.environ["DATABASE_URL"]) as connection:
            connection.execute(
                "DELETE FROM ai_svc.analyses WHERE requested_by = %s",
                (requested_by,),
            )
