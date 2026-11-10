import hashlib

from .redaction import redact


def embed(text: str, dimensions: int = 16) -> list[float]:
    """Deterministic local embedding seam; replace with the chosen provider."""
    # Every caller goes through here, so nothing reaches the provider unredacted.
    digest = hashlib.sha256(redact(text).encode("utf-8")).digest()
    return [round((digest[index] / 127.5) - 1, 6) for index in range(dimensions)]
