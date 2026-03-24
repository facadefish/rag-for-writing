from fastapi.testclient import TestClient

from backend.common.config import get_settings
from backend.model_hub.main import app as model_hub_app


def _auth() -> dict[str, str]:
    return {"Authorization": "Bearer local-test-key"}


def _prepare_mock_env(monkeypatch) -> None:
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("OPENAI_API_KEY", "")
    monkeypatch.setenv("MODEL_PROVIDER_DEFAULT", "openai")
    monkeypatch.setenv("MODEL_NAME_DEFAULT", "gpt-4o-mini")
    get_settings.cache_clear()


def test_openai_compat_requires_bearer_auth(monkeypatch) -> None:
    _prepare_mock_env(monkeypatch)
    client = TestClient(model_hub_app)
    response = client.post("/v1/responses", json={"model": "gpt-4o-mini", "input": "hello"})
    assert response.status_code == 401
    assert response.json()["error"]["type"] == "authentication_error"


def test_openai_compat_chat_completions_non_stream(monkeypatch) -> None:
    _prepare_mock_env(monkeypatch)
    client = TestClient(model_hub_app)
    response = client.post(
        "/v1/chat/completions",
        headers=_auth(),
        json={"model": "gpt-4o-mini", "messages": [{"role": "user", "content": "hello"}], "stream": False},
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["object"] == "chat.completion"
    assert payload["model"] == "gpt-4o-mini"
    assert payload["choices"][0]["message"]["role"] == "assistant"


def test_openai_compat_chat_completions_stream(monkeypatch) -> None:
    _prepare_mock_env(monkeypatch)
    client = TestClient(model_hub_app)
    with client.stream(
        "POST",
        "/v1/chat/completions",
        headers=_auth(),
        json={"model": "gpt-4o-mini", "messages": [{"role": "user", "content": "hello"}], "stream": True},
    ) as response:
        content = b"".join(response.iter_bytes()).decode("utf-8")
    assert response.status_code == 200
    assert "data: [DONE]" in content
    assert "chat.completion.chunk" in content


def test_openai_compat_responses_endpoints(monkeypatch) -> None:
    _prepare_mock_env(monkeypatch)
    client = TestClient(model_hub_app)
    create = client.post(
        "/v1/responses",
        headers=_auth(),
        json={"model": "gpt-4o-mini", "input": "hello"},
    )
    assert create.status_code == 200
    response_id = create.json()["id"]
    assert create.json()["object"] == "response"

    get_one = client.get(f"/v1/responses/{response_id}", headers=_auth())
    assert get_one.status_code == 200
    assert get_one.json()["id"] == response_id

    input_items = client.get(f"/v1/responses/{response_id}/input_items", headers=_auth())
    assert input_items.status_code == 200
    assert input_items.json()["object"] == "list"

    cancel = client.post(f"/v1/responses/{response_id}/cancel", headers=_auth())
    assert cancel.status_code == 200
    assert cancel.json()["status"] == "cancelled"

    delete = client.delete(f"/v1/responses/{response_id}", headers=_auth())
    assert delete.status_code == 200
    assert delete.json()["id"] == response_id


def test_openai_compat_models_endpoints(monkeypatch) -> None:
    _prepare_mock_env(monkeypatch)
    client = TestClient(model_hub_app)
    list_resp = client.get("/v1/models", headers=_auth())
    assert list_resp.status_code == 200
    assert list_resp.json()["object"] == "list"
    model_id = list_resp.json()["data"][0]["id"]
    get_resp = client.get(f"/v1/models/{model_id}", headers=_auth())
    assert get_resp.status_code == 200
    assert get_resp.json()["id"] == model_id
