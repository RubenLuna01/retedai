import logging
import os
from uuid import uuid4

from psycopg import Error
from psycopg.rows import dict_row
from psycopg_pool import ConnectionPool

from .chunking import split_into_chunks
from .embeddings import EmbeddingUnavailable, embed_texts
from .models import Chunk, Document, SourceType

# Combined score = keyword rank from documents + best chunk similarity from chunks.
# Weights are the SCRUM-34 decision: a word match still outranks a match by meaning alone.
KEYWORD_WEIGHT = 0.9
VECTOR_WEIGHT = 0.1

# ts_headline marks matches with these; search.py escapes the snippet and turns them into <mark>.
MARK_START = "\x01"
MARK_END = "\x02"
HEADLINE_OPTIONS = (
    f'StartSel="{MARK_START}", StopSel="{MARK_END}", '
    'MaxWords=35, MinWords=15, ShortWord=3, MaxFragments=2, FragmentDelimiter=" … "'
)

SEARCH_LIMIT = 10

# A document with no shared word still matches when its closest chunk scores at least
# this (1 - cosine distance / 2, so 0.65 is cosine 0.30). Measured on the seed data with
# text-embedding-3-small: paraphrases of a runbook scored 0.64-0.72 and unrelated
# queries 0.55-0.64, so weak matches are dropped rather than returned to fill the list.
MIN_VECTOR_SCORE = 0.65

# Any query word may match: plainto_tsquery joins words with &, so swap it for |.
# A document is a candidate when it shares a word with the query or its closest chunk
# passes MIN_VECTOR_SCORE; each appears once, scored and snippeted by that closest chunk.
# A NULL vector (provider unavailable) leaves keyword matching alone. Callers may raise
# min_keyword_score so a word match alone must be stronger, and exclude one source_ref. A query of only
# stop words has no words to match and no meaning to search, so it returns nothing.
# Ties on the rounded score: runbooks first, then newest, then id, so the order never changes between calls.
_SEARCH_SQL = """
    WITH q AS (
        SELECT replace(plainto_tsquery('english', %(q)s)::text, '&', '|')::tsquery AS tsq
    ),
    best_chunks AS (
        SELECT DISTINCT ON (c.document_id) c.document_id, c.content,
               1 - (c.embedding <=> %(vector)s::vector) / 2 AS vector_score
        FROM knowledge_svc.chunks c
        WHERE %(vector)s::vector IS NOT NULL
        ORDER BY c.document_id, c.embedding <=> %(vector)s::vector, c.position
    ),
    matches AS (
        SELECT d.id, d.source_type, d.source_ref, d.title, d.content, d.updated_at,
               ts_rank_cd(d.search_tsv, q.tsq, 32) AS keyword_score,
               b.vector_score, b.content AS chunk_content
        FROM knowledge_svc.documents d
        CROSS JOIN q
        LEFT JOIN best_chunks b ON b.document_id = d.id
        WHERE numnode(q.tsq) > 0
          AND d.allowed_roles && %(roles)s::text[]
          AND (%(exclude_source_ref)s::text IS NULL OR d.source_ref IS DISTINCT FROM %(exclude_source_ref)s::text)
          AND ((d.search_tsv @@ q.tsq AND ts_rank_cd(d.search_tsv, q.tsq, 32) >= %(min_keyword_score)s)
               OR b.vector_score >= %(min_vector_score)s)
    )
    SELECT m.id, m.source_type, m.source_ref, m.title, m.content,
           ts_headline('english', translate(coalesce(m.chunk_content, m.content), %(marks)s, ''),
                       q.tsq, %(options)s) AS snippet,
           round((%(keyword_weight)s * m.keyword_score
                  + %(vector_weight)s * coalesce(m.vector_score, 0))::numeric, 4)::float AS score
    FROM matches m
    CROSS JOIN q
    ORDER BY score DESC,
             CASE m.source_type WHEN 'runbook' THEN 0 WHEN 'past_case' THEN 1 ELSE 2 END,
             m.updated_at DESC,
             m.id
    LIMIT %(limit)s
"""


logger = logging.getLogger(__name__)


class KnowledgeStoreUnavailable(Exception):
    pass


def _vector_literal(vector: list[float]) -> str:
    return "[" + ",".join(str(value) for value in vector) + "]"


def _embedding_input(title: str, chunk: str) -> str:
    """The text embedded for a chunk: the title gives a chunk from deep in a document its context."""
    return f"{title}\n\n{chunk}"


def _insert_chunks(connection, document_id: str, chunks: list[str], vectors: list[list[float]]) -> None:
    for position, (chunk, vector) in enumerate(zip(chunks, vectors)):
        connection.execute(
            """
            INSERT INTO knowledge_svc.chunks (id, document_id, position, content, embedding)
            VALUES (%s, %s, %s, %s, %s::vector)
            """,
            (str(uuid4()), document_id, position, chunk, _vector_literal(vector)),
        )


class KnowledgeRepository:
    """Documents and chunks in the knowledge_svc schema."""

    def __init__(self) -> None:
        self._pool: ConnectionPool | None = None

    def _get_pool(self) -> ConnectionPool:
        if self._pool is None:
            self._pool = ConnectionPool(
                conninfo=os.environ["DATABASE_URL"],
                kwargs={"row_factory": dict_row},
                min_size=1,
                max_size=5,
                check=ConnectionPool.check_connection,
            )
        return self._pool

    def add(
        self, title: str, content: str, source_type: SourceType, source_ref: str | None = None
    ) -> Document:
        document_id = str(uuid4())
        chunks = split_into_chunks(content)
        # Raises EmbeddingUnavailable before anything is written, so no document is stored without vectors.
        vectors = embed_texts([_embedding_input(title, chunk) for chunk in chunks])
        try:
            # One transaction: a document is never stored without all its chunks.
            with self._get_pool().connection() as connection:
                connection.execute(
                    """
                    INSERT INTO knowledge_svc.documents (id, source_type, source_ref, title, content)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (document_id, source_type, source_ref, title, content),
                )
                _insert_chunks(connection, document_id, chunks, vectors)
        except Error as error:
            raise KnowledgeStoreUnavailable(str(error)) from error
        return Document(
            id=document_id,
            source_type=source_type,
            source_ref=source_ref,
            title=title,
            content=content,
            chunks=[Chunk(content=chunk, vector=vector) for chunk, vector in zip(chunks, vectors)],
        )

    def search(
        self,
        query: str,
        roles: list[str],
        limit: int = SEARCH_LIMIT,
        *,
        min_keyword_score: float = 0.0,
        exclude_source_ref: str | None = None,
    ) -> tuple[list[dict], bool]:
        """Return the matching rows and whether matching by meaning ran (False: words only)."""
        try:
            vector = _vector_literal(embed_texts([query])[0])
        except EmbeddingUnavailable as error:
            # A NULL vector scores 0, so ranking falls back to keyword rank alone.
            logger.warning("Embedding unavailable, searching by keyword only: %s", error)
            vector = None
        params = {
            "q": query,
            "roles": roles,
            "vector": vector,
            "marks": MARK_START + MARK_END,
            "options": HEADLINE_OPTIONS,
            "keyword_weight": KEYWORD_WEIGHT,
            "vector_weight": VECTOR_WEIGHT,
            "min_vector_score": MIN_VECTOR_SCORE,
            "min_keyword_score": min_keyword_score,
            "exclude_source_ref": exclude_source_ref,
            "limit": limit,
        }
        try:
            with self._get_pool().connection() as connection:
                return connection.execute(_SEARCH_SQL, params).fetchall(), vector is not None
        except Error as error:
            raise KnowledgeStoreUnavailable(str(error)) from error

    def reindex_missing(self) -> int:
        """Chunk and embed every document that has no chunks; returns how many were indexed."""
        try:
            with self._get_pool().connection() as connection:
                documents = connection.execute(
                    """
                    SELECT d.id, d.title, d.content FROM knowledge_svc.documents d
                    WHERE NOT EXISTS (SELECT 1 FROM knowledge_svc.chunks c WHERE c.document_id = d.id)
                    ORDER BY d.created_at, d.id
                    """
                ).fetchall()
        except Error as error:
            raise KnowledgeStoreUnavailable(str(error)) from error
        chunked = [(document, split_into_chunks(document["content"])) for document in documents]
        chunked = [(document, chunks) for document, chunks in chunked if chunks]
        if not chunked:
            return 0
        # One provider call for every chunk; it fails before anything is written.
        vectors = embed_texts(
            [_embedding_input(document["title"], chunk) for document, chunks in chunked for chunk in chunks]
        )
        try:
            # One transaction: a failure leaves every document unindexed, ready for a rerun.
            with self._get_pool().connection() as connection:
                start = 0
                for document, chunks in chunked:
                    _insert_chunks(connection, str(document["id"]), chunks, vectors[start : start + len(chunks)])
                    start += len(chunks)
        except Error as error:
            raise KnowledgeStoreUnavailable(str(error)) from error
        return len(chunked)


repository = KnowledgeRepository()
