from backend.model_hub.services.providers import invoke_adapter
from backend.model_hub.services.providers.base import AdapterRequest


class ProviderRepository:
    def generate(self, provider: str, model: str, task_type: str, prompt: str) -> str:
        request = AdapterRequest(
            provider=provider,
            model=model,
            prompt=prompt,
            task_type=task_type,
        )
        return invoke_adapter(request)


provider_repository = ProviderRepository()
