from typing import Literal

from pydantic import BaseModel, Field

# Matches the CHECK constraint on knowledge_svc.documents.source_type.
SourceType = Literal["runbook", "past_case", "doc"]


class Chunk(BaseModel):
    content: str
    vector: list[float] = Field(default_factory=list)


class Document(BaseModel):
    id: str
    source_type: SourceType
    source_ref: str | None = None
    title: str
    content: str
    chunks: list[Chunk] = Field(default_factory=list)


class SearchResult(BaseModel):
    id: str
    type: SourceType
    title: str
    snippet: str  # HTML-escaped; only <mark> tags, at most SNIPPET_MAX_CHARS visible characters
    content: str
    score: float
