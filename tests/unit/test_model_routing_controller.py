from backend.common.config import get_settings
from backend.model_hub.models import GenerateRequest
from backend.model_hub.routing.controller.model_routing_controller import model_routing_controller


def test_model_routing_controller_generate(monkeypatch) -> None:
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("MODEL_PROVIDER_DEFAULT", "openai")
    monkeypatch.setenv("OPENAI_API_KEY", "")
    get_settings.cache_clear()
    response = model_routing_controller.generate(
        GenerateRequest(task_type="rewrite", prompt="hello", context="world")
    )
    assert response.provider in {"openai", "deepseek", "glm", "kimi", "claude"}
    assert isinstance(response.quality_score, float)


def test_model_routing_controller_usage_shape(monkeypatch) -> None:
    monkeypatch.setenv("APP_ENV", "development")
    monkeypatch.setenv("OPENAI_API_KEY", "")
    get_settings.cache_clear()
    usage = model_routing_controller.usage()
    assert isinstance(usage, list)
