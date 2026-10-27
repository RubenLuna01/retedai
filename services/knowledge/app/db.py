import os
from uuid import uuid4

from psycopg import Error
from psycopg.rows import dict_row
from psycopg_pool import ConnectionPool

from .embeddings import embed
from .models import Chunk, Document, SourceType


class KnowledgeStoreUnavailable(Exception):
    pass


def _vector_literal(vector: list[float]) -> str:
    return "[" + ",".join(str(value) for value in vector) + "]"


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
        vector = embed(content)
        try:
            # One transaction: a document is never stored without its chunk.
            with self._get_pool().connection() as connection:
                connection.execute(
                    """
                    INSERT INTO knowledge_svc.documents (id, source_type, source_ref, title, content)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (document_id, source_type, source_ref, title, content),
                )
                connection.execute(
                    """
                    INSERT INTO knowledge_svc.chunks (id, document_id, position, content, embedding)
                    VALUES (%s, %s, 0, %s, %s::vector)
                    """,
                    (str(uuid4()), document_id, content, _vector_literal(vector)),
                )
        except Error as error:
            raise KnowledgeStoreUnavailable(str(error)) from error
        return Document(
            id=document_id,
            source_type=source_type,
            source_ref=source_ref,
            title=title,
            content=content,
            chunks=[Chunk(content=content, vector=vector)],
        )


repository = KnowledgeRepository()
