from fastapi.testclient import TestClient

from backend.common.config import get_settings
from backend.model_hub.main import app as model_hub_app


def test_model_generate_endpoint_uses_selected_provider(monkeypatch) -> None:
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("MODEL_PROVIDER_DEFAULT", "deepseek")
    monkeypatch.setenv("MODEL_NAME_DEFAULT", "deepseek-chat")
    monkeypatch.setenv("DEEPSEEK_API_KEY", "")
    get_settings.cache_clear()
    client = TestClient(model_hub_app)
    response = client.post(
        "/api/v1/models/generate",
        json={"task_type": "unknown", "prompt": "hello", "context": ""},
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["provider"] == "deepseek"
    assert payload["model"] == "deepseek-chat"
    assert payload["content"].startswith("[mock:deepseek:deepseek-chat]")
