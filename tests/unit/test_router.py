from backend.common.config import get_settings
from backend.model_hub.services.router import select_model, select_model_route


def test_select_model_default(monkeypatch) -> None:
    monkeypatch.setenv("MODEL_PROVIDER_DEFAULT", "openai")
    monkeypatch.setenv("OPENAI_MODEL_DEFAULT", "gpt-4o-mini")
    get_settings.cache_clear()
    assert select_model("unknown") == "gpt-4o-mini"


def test_select_model_route_default(monkeypatch) -> None:
    monkeypatch.setenv("MODEL_PROVIDER_DEFAULT", "deepseek")
    monkeypatch.setenv("MODEL_NAME_DEFAULT", "deepseek-chat")
    get_settings.cache_clear()
    route = select_model_route("unknown")
    assert route.provider == "deepseek"
    assert route.model == "deepseek-chat"
