import logging
from uuid import UUID

from fastapi import Depends, FastAPI, HTTPException, Query, Request, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator

from .auth import CurrentUser, get_current_user, require_roles
from .case_client import CaseNotFound, CaseServiceUnavailable, DownstreamAuthError, fetch_case
from .db import KnowledgeStoreUnavailable, repository
from .embeddings import EmbeddingUnavailable
from .models import CaseSearchResponse, Document, SearchResult, SourceType
from .search import search

app = FastAPI(title="reTedAI Knowledge Service", version="0.1.0")
logger = logging.getLogger(__name__)

CASE_SEARCH_LIMIT = 5
# A case's title and description share some common word with almost any document. One
# mention of one word in a document's body ranks exactly 0.286 (weight 0.4, normalised
# 0.4 / 1.4), so a word match alone must rank above that; weaker word matches still count
# when the meaning also passes MIN_VECTOR_SCORE. Measured on the seed data: real word
# matches ranked 0.75-0.82, single-word coincidences 0.286.
CASE_MIN_KEYWORD_SCORE = 0.3


class CreateDocumentRequest(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    content: str = Field(min_length=10)
    source_type: SourceType = "doc"
    source_ref: str | None = Field(default=None, max_length=255)

    @field_validator("content")
    @classmethod
    def content_not_blank(cls, value: str) -> str:
        # Blank content has no chunks to embed, so the document could never be found by meaning.
        if not value.strip():
            raise ValueError("content must not be blank")
        return value


def _store_unavailable() -> HTTPException:
    return HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Knowledge store is unavailable")


@app.exception_handler(DownstreamAuthError)
def downstream_auth_error(request: Request, error: DownstreamAuthError) -> JSONResponse:
    """The Case service rejected the forwarded token: report it as the caller's auth error, not an outage."""
    if error.status_code == 401:
        return JSONResponse(
            {"detail": "Invalid or expired token"},
            status_code=401,
            headers={"WWW-Authenticate": "Bearer"},
        )
    return JSONResponse({"detail": "Not allowed by a downstream service"}, status_code=403)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "knowledge"}


@app.post(
    "/documents",
    response_model=Document,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_roles("admin"))],
)
def create_document(payload: CreateDocumentRequest) -> Document:
    try:
        return repository.add(payload.title, payload.content, payload.source_type, payload.source_ref)
    except EmbeddingUnavailable as error:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Embedding provider is unavailable"
        ) from error
    except KnowledgeStoreUnavailable as error:
        raise _store_unavailable() from error


@app.get("/search", response_model=list[SearchResult])
def search_documents(
    q: str = Query(min_length=1, max_length=500),
    user: CurrentUser = Depends(get_current_user),
) -> list[SearchResult]:
    try:
        results, _ = search(q, user.roles)
    except KnowledgeStoreUnavailable as error:
        raise _store_unavailable() from error
    return results


@app.get("/cases/{case_id}/search", response_model=CaseSearchResponse)
def search_for_case(case_id: str, user: CurrentUser = Depends(get_current_user)) -> CaseSearchResponse:
    """Knowledge relevant to one case, found from its title and description."""
    try:
        parsed_case_id = UUID(case_id)
    except ValueError as error:
        raise HTTPException(status_code=404, detail="Case not found") from error

    try:
        # Read as the caller on every request, so the case and the caller's access are always current.
        case = fetch_case(parsed_case_id, user.authorization)
    except CaseNotFound as error:
        raise HTTPException(status_code=404, detail="Case not found") from error
    except CaseServiceUnavailable as error:
        logger.warning("Case service unavailable for case %s: %s", parsed_case_id, error)
        raise HTTPException(status_code=503, detail="Case service is unavailable") from error

    try:
        results, by_meaning = search(
            f"{case['title']}\n\n{case['description']}",
            user.roles,
            CASE_SEARCH_LIMIT,
            min_keyword_score=CASE_MIN_KEYWORD_SCORE,
            # A resolved case is also a past-case document; it is not knowledge about itself.
            exclude_source_ref=str(parsed_case_id),
        )
    except KnowledgeStoreUnavailable as error:
        raise _store_unavailable() from error
    return CaseSearchResponse(
        case_id=str(parsed_case_id),
        search_mode="hybrid" if by_meaning else "keyword_fallback",
        results=results,
    )
