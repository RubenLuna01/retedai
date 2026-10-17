from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health() -> None:
    assert client.get("/health").json() == {"status": "ok", "service": "auth"}
    assert client.get("/auth/health").json() == {"status": "ok", "service": "auth"}
