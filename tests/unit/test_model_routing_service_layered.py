import pytest

from backend.common.config import get_settings
from backend.model_hub.routing.middleware.builtins import prompt_normalize_middleware
from backend.model_hub.routing.model.entities import GenerationContext, RouteDecision
from backend.model_hub.routing.service.model_routing_service import model_routing_service


def test_model_routing_service_cache_hit(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("MODEL_PROVIDER_DEFAULT", "openai")
    monkeypatch.setenv("OPENAI_API_KEY", "")
    get_settings.cache_clear()
    first = model_routing_service.generate("rewrite", "hello", "ctx")
    second = model_routing_service.generate("rewrite", "hello", "ctx")
    assert first.cached is False
    assert second.cached is True
    assert second.provider == "openai"


def test_model_routing_service_switch_provider(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("MODEL_PROVIDER_DEFAULT", "deepseek")
    monkeypatch.setenv("MODEL_NAME_DEFAULT", "deepseek-chat")
    monkeypatch.setenv("DEEPSEEK_API_KEY", "")
    get_settings.cache_clear()
    result = model_routing_service.generate("unknown", "route", "")
    assert result.provider == "deepseek"
    assert result.model == "deepseek-chat"
    assert result.content.startswith("[mock:deepseek:deepseek-chat]")


def test_prompt_normalize_middleware() -> None:
    route = RouteDecision(provider="openai", model="gpt-4o-mini", task_type="rewrite")
    context = GenerationContext(
        task_type="rewrite",
        prompt=" hi ",
        context=" evidence ",
        route=route,
        prompt_with_context="",
        cache_key="k",
    )

    def terminal(ctx: GenerationContext) -> str:
        return ctx.prompt_with_context

    output = prompt_normalize_middleware(context, terminal)
    assert "上下文" in output
    assert output.startswith("hi")
