from backend.model_hub.services.providers.base import AdapterRequest, BaseModelAdapter, ModelInvocationError
from backend.model_hub.services.providers.claude_adapter import ClaudeAdapter
from backend.model_hub.services.providers.deepseek_adapter import DeepSeekAdapter
from backend.model_hub.services.providers.glm_adapter import GLMAdapter
from backend.model_hub.services.providers.kimi_adapter import KimiAdapter
from backend.model_hub.services.providers.openai_adapter import OpenAIAdapter

ADAPTERS: dict[str, BaseModelAdapter] = {
    "openai": OpenAIAdapter(),
    "deepseek": DeepSeekAdapter(),
    "glm": GLMAdapter(),
    "kimi": KimiAdapter(),
    "claude": ClaudeAdapter(),
}


def get_adapter(provider: str) -> BaseModelAdapter:
    adapter = ADAPTERS.get(provider)
    if adapter is None:
        supported = ", ".join(sorted(ADAPTERS.keys()))
        raise ModelInvocationError(f"不支持的模型提供方: {provider}，可选: {supported}")
    return adapter


def invoke_adapter(request: AdapterRequest) -> str:
    adapter = get_adapter(request.provider)
    return adapter.generate(request)
