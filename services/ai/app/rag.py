import os
from datetime import datetime, timezone
from uuid import UUID

import httpx

from .auth import CurrentUser
from .case_client import DownstreamAuthError, fetch_case
from .llm import call_llm, call_openai_analysis
from .prompts import build_case_analysis_prompt, build_prompt
from .schemas import AnalysisResponse

# The Knowledge service rejects search queries longer than this.
KNOWLEDGE_QUERY_MAX_LENGTH = 500


async def search_knowledge(query: str, authorization: str) -> tuple[list[str], list[str]]:
    """Return matched document contents and ids; empty when Knowledge is unreachable.

    A rejected token (401/403) is raised instead, since it is the caller's problem, not an outage.
    """
    knowledge_url = os.getenv("KNOWLEDGE_SERVICE_URL", "http://localhost:8003")
    context: list[str] = []
    sources: list[str] = []
    try:
        async with httpx.AsyncClient(timeout=3) as client:
            response = await client.get(
                f"{knowledge_url}/search",
                params={"q": query[:KNOWLEDGE_QUERY_MAX_LENGTH]},
                headers={"authorization": authorization},
            )
            if response.status_code in (401, 403):
                raise DownstreamAuthError(response.status_code)
            response.raise_for_status()
            for result in response.json()[:5]:
                context.append(result["content"])
                sources.append(result["id"])
    except httpx.HTTPError:
        pass
    return context, sources


async def diagnose(question: str, user: CurrentUser) -> tuple[str, list[str]]:
    context, sources = await search_knowledge(question, user.authorization)
    return await call_llm(build_prompt(question, context)), sources


async def analyze_case(case_id: UUID, user: CurrentUser) -> AnalysisResponse:
    case = await fetch_case(case_id, user.authorization)
    context, sources = await search_knowledge(
        f"{case['title']} {case['description']}", user.authorization
    )
    result, model = await call_openai_analysis(build_case_analysis_prompt(case, context))
    return AnalysisResponse(
        case_id=case_id,
        causes=result.causes,
        recommendations=result.recommendations,
        sources=sources,
        source_model=model,
        generated_at=datetime.now(timezone.utc),
    )
