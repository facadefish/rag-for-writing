from backend.model_hub.services.providers import invoke_adapter
from backend.model_hub.services.providers.base import AdapterRequest
from backend.model_hub.services.router import ModelRoute


def generate_by_route(route: ModelRoute, task_type: str, prompt: str) -> str:
    return invoke_adapter(
        AdapterRequest(
            provider=route.provider,
            model=route.model,
            prompt=prompt,
            task_type=task_type,
        )
    )
