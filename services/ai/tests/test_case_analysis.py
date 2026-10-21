import asyncio
import importlib
from types import SimpleNamespace
from uuid import UUID

import pytest
from fastapi.testclient import TestClient

from app.main import app

CASE_ID = UUID("12345678-1234-5678-1234-567812345678")


@pytest.fixture
def analysis_api():
    auth = pytest.importorskip(
        "app.auth",
        reason="PENDING: SCRUM-38 analysis endpoint and authentication code are not on this branch",
    )
    case_client = pytest.importorskip(
        "app.case_client",
        reason="PENDING: SCRUM-38 analysis endpoint and case client are not on this branch",
    )
    llm = pytest.importorskip(
        "app.llm",
        reason="PENDING: SCRUM-38 structured analysis provider is not on this branch",
    )
    rag = pytest.importorskip(
        "app.rag",
        reason="PENDING: SCRUM-38 case analysis orchestration is not on this branch",
    )
    schemas = pytest.importorskip(
        "app.schemas",
        reason="PENDING: SCRUM-38 analysis response schema is not on this branch",
    )
    main = importlib.import_module("app.main")

    if not any(
        route.path == "/cases/{case_id}/analyze" and "POST" in route.methods
        for route in app.routes
    ):
        pytest.skip("PENDING: POST /cases/{case_id}/analyze is not implemented")

    user = auth.CurrentUser(id="test-user", roles=["analyst"], token="test-token")
    previous_overrides = app.dependency_overrides.copy()
    app.dependency_overrides[auth.get_current_user] = lambda: user
    try:
        with TestClient(app) as client:
            yield SimpleNamespace(
                client=client,
                main=main,
                case_client=case_client,
                llm=llm,
                rag=rag,
                schemas=schemas,
            )
    finally:
        app.dependency_overrides.clear()
        app.dependency_overrides.update(previous_overrides)


def test_analyze_case_returns_structured_result(analysis_api, monkeypatch) -> None:
    result = analysis_api.schemas.AnalysisResult(
        causes=["A recent deployment changed a dependency."],
        recommendations=[{"step": 1, "text": "Review the latest deployment."}],
    )

    async def fake_fetch_case(case_id, authorization):
        assert case_id == CASE_ID
        return {
            "title": "Checkout latency",
            "description": "Requests are slow",
            "priority": "high",
            "status": "open",
        }

    async def fake_search_knowledge(query, authorization):
        assert query == "Checkout latency Requests are slow"
        return ["Matched runbook"], ["runbook-1"]

    async def fake_call_openai_analysis(prompt):
        assert "Matched runbook" in prompt
        return result, "test-model"

    monkeypatch.setattr(analysis_api.rag, "fetch_case", fake_fetch_case)
    monkeypatch.setattr(analysis_api.rag, "search_knowledge", fake_search_knowledge)
    monkeypatch.setattr(
        analysis_api.rag, "call_openai_analysis", fake_call_openai_analysis
    )

    response = analysis_api.client.post(f"/cases/{CASE_ID}/analyze")

    assert response.status_code == 200
    assert response.json()["case_id"] == str(CASE_ID)
    assert response.json()["causes"] == result.causes
    assert response.json()["recommendations"] == [
        {"step": 1, "text": "Review the latest deployment."}
    ]
    assert response.json()["sources"] == ["runbook-1"]
    assert response.json()["source_model"] == "test-model"


def test_analyze_case_returns_not_found_for_missing_case(
    analysis_api, monkeypatch
) -> None:
    async def missing_case(case_id, authorization):
        raise analysis_api.case_client.CaseNotFound(str(case_id))

    monkeypatch.setattr(analysis_api.rag, "fetch_case", missing_case)

    response = analysis_api.client.post(f"/cases/{CASE_ID}/analyze")

    assert response.status_code == 404
    assert response.json() == {"detail": "Case not found"}


def test_analyze_case_returns_bad_gateway_for_provider_error(
    analysis_api, monkeypatch
) -> None:
    async def fake_fetch_case(case_id, authorization):
        return {
            "title": "Checkout latency",
            "description": "Requests are slow",
            "priority": "high",
            "status": "open",
        }

    async def fake_search_knowledge(query, authorization):
        return [], []

    class FakeResponses:
        async def parse(self, **kwargs):
            raise analysis_api.llm.OpenAIError("provider details stay server-side")

    class FakeOpenAIClient:
        responses = FakeResponses()

        async def __aenter__(self):
            return self

        async def __aexit__(self, exc_type, exc_value, traceback):
            return None

    monkeypatch.setattr(analysis_api.rag, "fetch_case", fake_fetch_case)
    monkeypatch.setattr(analysis_api.rag, "search_knowledge", fake_search_knowledge)
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.setattr(
        analysis_api.llm,
        "AsyncOpenAI",
        lambda **kwargs: FakeOpenAIClient(),
    )

    response = analysis_api.client.post(f"/cases/{CASE_ID}/analyze")

    assert response.status_code == 502
    assert response.json() == {"detail": "AI analysis is currently unavailable"}


def test_openai_unparsed_response_is_reported_as_provider_error(
    analysis_api, monkeypatch
) -> None:
    class FakeResponses:
        async def parse(self, **kwargs):
            return SimpleNamespace(output_parsed=None)

    class FakeOpenAIClient:
        responses = FakeResponses()

        async def __aenter__(self):
            return self

        async def __aexit__(self, exc_type, exc_value, traceback):
            return None

    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.setattr(
        analysis_api.llm,
        "AsyncOpenAI",
        lambda **kwargs: FakeOpenAIClient(),
    )

    async def call_provider():
        with pytest.raises(
            analysis_api.llm.AnalysisProviderError,
            match="OpenAI returned no analysis",
        ):
            await analysis_api.llm.call_openai_analysis("test prompt")

    asyncio.run(call_provider())


def test_analyze_case_returns_bad_gateway_for_malformed_openai_response(
    analysis_api, monkeypatch
) -> None:
    async def fake_fetch_case(case_id, authorization):
        return {
            "title": "Checkout latency",
            "description": "Requests are slow",
            "priority": "high",
            "status": "open",
        }

    async def fake_search_knowledge(query, authorization):
        return [], []

    class FakeResponses:
        async def parse(self, **kwargs):
            return analysis_api.schemas.AnalysisResult.model_validate(
                {"causes": [], "recommendations": []}
            )

    class FakeOpenAIClient:
        responses = FakeResponses()

        async def __aenter__(self):
            return self

        async def __aexit__(self, exc_type, exc_value, traceback):
            return None

    monkeypatch.setattr(analysis_api.rag, "fetch_case", fake_fetch_case)
    monkeypatch.setattr(analysis_api.rag, "search_knowledge", fake_search_knowledge)
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.setattr(
        analysis_api.llm,
        "AsyncOpenAI",
        lambda **kwargs: FakeOpenAIClient(),
    )

    response = analysis_api.client.post(f"/cases/{CASE_ID}/analyze")

    assert response.status_code == 502
    assert response.json() == {"detail": "AI analysis is currently unavailable"}
