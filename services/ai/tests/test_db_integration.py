"""PostgreSQL integration tests for saved AI analyses."""

import asyncio
import os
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
