from fastapi.testclient import TestClient

from backend.gateway.main import app as gateway_app


def test_gateway_health() -> None:
    client = TestClient(gateway_app)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
