import httpx
import pytest

from backend.common.config import get_settings
from backend.model_hub.services.providers import get_adapter, invoke_adapter
from backend.model_hub.services.providers.base import AdapterRequest
from backend.model_hub.services.providers.claude_adapter import ClaudeAdapter
from backend.model_hub.services.providers.openai_adapter import OpenAIAdapter


@pytest.mark.parametrize("provider", ["openai", "deepseek", "glm", "kimi", "claude"])
def test_all_adapters_support_mock_mode(provider: str, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("OPENAI_API_KEY", "")
    monkeypatch.setenv("DEEPSEEK_API_KEY", "")
    monkeypatch.setenv("GLM_API_KEY", "")
    monkeypatch.setenv("KIMI_API_KEY", "")
    monkeypatch.setenv("CLAUDE_API_KEY", "")
    get_settings.cache_clear()
    content = invoke_adapter(
        AdapterRequest(
            provider=provider,
            model="unit-test-model",
            prompt="hello",
            task_type="rewrite",
        )
    )
    assert content.startswith(f"[mock:{provider}:unit-test-model]")


def test_openai_adapter_retries_then_succeeds(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("OPENAI_API_KEY", "token")
    monkeypatch.setenv("OPENAI_BASE_URL", "https://example.com/v1")
    monkeypatch.setenv("MODEL_MAX_RETRIES", "1")
    monkeypatch.setenv("MODEL_RETRY_BACKOFF_SECONDS", "0.1")
    get_settings.cache_clear()
    monkeypatch.setattr("backend.model_hub.services.providers.base.sleep", lambda _: None)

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

    monkeypatch.setattr("backend.model_hub.services.providers.base.httpx.Client", FakeClient)
    adapter = OpenAIAdapter()
    content = adapter.generate(
        AdapterRequest(provider="openai", model="gpt-4o-mini", prompt="retry", task_type="review")
    )
    assert content == "ok"
    assert calls["count"] == 2


def test_claude_adapter_parse_response() -> None:
    adapter = ClaudeAdapter()
    content = adapter.parse_response({"content": [{"type": "text", "text": "a"}, {"type": "text", "text": "b"}]})
    assert content == "ab"


def test_get_adapter_rejects_unknown_provider() -> None:
    with pytest.raises(Exception):
        get_adapter("unknown")


def test_openai_payload_supports_messages_format() -> None:
    adapter = OpenAIAdapter()
    payload = adapter.build_payload(
        AdapterRequest(
            provider="openai",
            model="gpt-4o-mini",
            prompt="ignored",
            task_type="rewrite",
            messages=[{"role": "system", "content": "s"}, {"role": "user", "content": "u"}],
        )
    )
    assert payload["messages"][0]["role"] == "system"
    assert payload["messages"][1]["content"] == "u"
