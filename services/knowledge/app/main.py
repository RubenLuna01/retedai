from fastapi import Depends, FastAPI, HTTPException, Query, status
from pydantic import BaseModel, Field, field_validator

from .auth import CurrentUser, get_current_user, require_roles
from .db import KnowledgeStoreUnavailable, repository
from .embeddings import EmbeddingUnavailable
from .models import Document, SearchResult, SourceType
from .search import search

app = FastAPI(title="reTedAI Knowledge Service", version="0.1.0")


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
        return search(q, user.roles)
    except KnowledgeStoreUnavailable as error:
        raise _store_unavailable() from error
