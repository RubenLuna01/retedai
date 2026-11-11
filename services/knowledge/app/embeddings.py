import hashlib
import os

from openai import OpenAI, OpenAIError

from .redaction import redact

# Stored vectors only compare with vectors from the same model and size, so these are
# not settings: changing either means a schema change and re-embedding every chunk.
EMBEDDING_MODEL = "text-embedding-3-small"
EMBEDDING_DIMENSIONS = 1536
# Short, so a slow provider costs a search little before it falls back to word matching.
EMBEDDING_TIMEOUT_SECONDS = 10
EMBEDDING_MAX_RETRIES = 1
# Well under the API's 2,048-input limit; ~2,000-character chunks keep each request small.
EMBEDDING_BATCH_SIZE = 100


class EmbeddingUnavailable(Exception):
    """The provider is unconfigured, unreachable, or returned something unusable."""


def embed(text: str, dimensions: int = 16) -> list[float]:
    """Deterministic local embedding seam; replace with the chosen provider."""
    # Every caller goes through here, so nothing reaches the provider unredacted.
    digest = hashlib.sha256(redact(text).encode("utf-8")).digest()
    return [round((digest[index] / 127.5) - 1, 6) for index in range(dimensions)]


def embed_texts(texts: list[str]) -> list[list[float]]:
    """Return one OpenAI embedding per text, in order. Each text is redacted before it is sent."""
    if not texts:
        return []
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise EmbeddingUnavailable("OPENAI_API_KEY is not set")
    redacted = [redact(text) for text in texts]
    if any(not text.strip() for text in redacted):
        raise ValueError("cannot embed empty text")

    vectors: list[list[float]] = []
    try:
        with OpenAI(
            api_key=api_key, timeout=EMBEDDING_TIMEOUT_SECONDS, max_retries=EMBEDDING_MAX_RETRIES
        ) as client:
            for start in range(0, len(redacted), EMBEDDING_BATCH_SIZE):
                batch = redacted[start : start + EMBEDDING_BATCH_SIZE]
                response = client.embeddings.create(
                    model=EMBEDDING_MODEL, input=batch, dimensions=EMBEDDING_DIMENSIONS
                )
                # The API may return items out of order; index says which input each belongs to.
                ordered = sorted(response.data, key=lambda item: item.index)
                if len(ordered) != len(batch):
                    raise EmbeddingUnavailable("provider returned the wrong number of embeddings")
                vectors.extend(item.embedding for item in ordered)
    except OpenAIError as error:
        raise EmbeddingUnavailable(str(error)) from error

    if any(len(vector) != EMBEDDING_DIMENSIONS for vector in vectors):
        raise EmbeddingUnavailable("provider returned embeddings of the wrong size")
    return vectors
