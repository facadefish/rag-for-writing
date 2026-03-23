import pytest

from backend.common.config import ConfigValidationException, get_settings
from backend.model_hub.services.router import select_model, select_model_route


def test_load_settings_from_env_overrides(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("OPENAI_BASE_URL", "https://example.com/v1")
    monkeypatch.setenv("OPENAI_MODEL_REWRITE", "gpt-rewrite-x")
    get_settings.cache_clear()
    settings = get_settings()
    assert str(settings.openai_base_url) == "https://example.com/v1"
    assert settings.openai_model_rewrite == "gpt-rewrite-x"


def test_router_uses_configured_models(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("MODEL_PROVIDER_DEFAULT", "glm")
    monkeypatch.setenv("MODEL_PROVIDER_OUTLINE", "glm")
    monkeypatch.setenv("MODEL_NAME_DEFAULT", "glm-4-flash")
    monkeypatch.setenv("MODEL_NAME_OUTLINE", "glm-4-plus")
    get_settings.cache_clear()
    assert select_model("outline") == "glm-4-plus"
    assert select_model("unknown-task") == "glm-4-flash"
    assert select_model_route("unknown-task").provider == "glm"


def test_production_requires_openai_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("OPENAI_API_KEY", "")
    get_settings.cache_clear()
    with pytest.raises(ConfigValidationException):
        get_settings()
