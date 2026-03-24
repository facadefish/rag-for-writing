from backend.model_hub.routing.repository.provider_repository import provider_repository
from backend.model_hub.services.router import ModelRoute


def generate_by_route(route: ModelRoute, task_type: str, prompt: str) -> str:
    return provider_repository.generate(route.provider, route.model, task_type, prompt)
