import os
from uuid import UUID

import httpx


class CaseNotFound(Exception):
    pass


class CaseServiceUnavailable(Exception):
    pass


async def fetch_case(case_id: UUID) -> dict:
    """Read a case through the Case service API, never its tables."""
    case_url = os.getenv("CASE_SERVICE_URL", "http://localhost:8001")
    try:
        async with httpx.AsyncClient(timeout=3) as client:
            response = await client.get(f"{case_url}/cases/{case_id}")
    except httpx.HTTPError as error:
        raise CaseServiceUnavailable(str(error)) from error

    if response.status_code == 404:
        raise CaseNotFound(str(case_id))
    if response.status_code >= 400:
        raise CaseServiceUnavailable(f"Case service returned {response.status_code}")
    return response.json()
