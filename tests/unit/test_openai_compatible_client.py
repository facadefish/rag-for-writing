import asyncio

import httpx
import pytest

from backend.common.config import get_settings
from backend.model_hub.services.openai_compatible_client import (
    OpenAICompatibleInvocationError,
    openai_compatible_client,
)


def test_generate_text_uses_mock_when_api_key_missing(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("OPENAI_API_KEY", "")
    monkeypatch.setenv("MODEL_PROVIDER_DEFAULT", "openai")
    monkeypatch.setenv("MODEL_NAME_DEFAULT", "gpt-4o-mini")
    get_settings.cache_clear()
    content = openai_compatible_client.generate_text(
        provider="openai",
        model="gpt-4o-mini",
        prompt="hello",
    )
    assert content.startswith("[mock:openai:gpt-4o-mini]")


def test_generate_text_retries_then_succeeds(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("OPENAI_API_KEY", "token")
    monkeypatch.setenv("OPENAI_BASE_URL", "https://example.com/v1")
    monkeypatch.setenv("MODEL_MAX_RETRIES", "1")
    monkeypatch.setenv("MODEL_RETRY_BACKOFF_SECONDS", "0.1")
    get_settings.cache_clear()
    monkeypatch.setattr("backend.model_hub.services.openai_compatible_client.sleep", lambda _: None)
    calls = {"count": 0}

    class FakeResponse:
        def raise_for_status(self) -> None:
            return None

        def json(self) -> dict:
            return {"choices": [{"message": {"content": "ok"}}]}

    class FakeClient:
        def __init__(self, *args, **kwargs) -> None:
            pass

        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc, tb) -> None:
            return None

        def post(self, *args, **kwargs):
            calls["count"] += 1
            if calls["count"] == 1:
                raise httpx.ConnectError("boom")
            return FakeResponse()

    monkeypatch.setattr("backend.model_hub.services.openai_compatible_client.httpx.Client", FakeClient)
    content = openai_compatible_client.generate_text(
        provider="openai",
        model="gpt-4o-mini",
        prompt="retry",
    )
    assert content == "ok"
    assert calls["count"] == 2


def test_resolve_target_supports_provider_prefixed_model(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("DEEPSEEK_API_KEY", "token")
    monkeypatch.setenv("DEEPSEEK_BASE_URL", "https://deepseek.example.com/v1")
    get_settings.cache_clear()
    target = openai_compatible_client.resolve_target(model="deepseek/deepseek-chat")
    assert target.provider == "deepseek"
    assert target.model == "deepseek-chat"
    assert target.base_url == "https://deepseek.example.com/v1"


def test_resolve_target_rejects_unknown_provider() -> None:
    with pytest.raises(OpenAICompatibleInvocationError):
        openai_compatible_client.resolve_target(model="unknown/some-model")


def test_request_json_normalizes_upstream_error(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("OPENAI_API_KEY", "token")
    get_settings.cache_clear()

    class FakeResponse:
        status_code = 429

        def json(self):
            return {"message": "rate limited"}

    class FakeAsyncClient:
        def __init__(self, *args, **kwargs):
            pass

        async def __aenter__(self):
            return self

        async def __aexit__(self, exc_type, exc, tb):
            return None

        async def request(self, *args, **kwargs):
            return FakeResponse()

    monkeypatch.setattr("backend.model_hub.services.openai_compatible_client.httpx.AsyncClient", FakeAsyncClient)
    monkeypatch.setattr(
        openai_compatible_client,
        "_provider_config",
        lambda provider: ("https://example.com/v1", "token"),
    )
    status, body = asyncio.run(
        openai_compatible_client.request_json(
            method="POST",
            path="/responses",
            payload={"model": "gpt-4o-mini", "input": "hello"},
            model="gpt-4o-mini",
        )
    )
    assert status == 429
    assert body["error"]["type"] == "api_error"
