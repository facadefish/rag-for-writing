from backend.model_hub.services.openai_compatible_client import openai_compatible_client


class ProviderRepository:
    def generate(self, provider: str, model: str, task_type: str, prompt: str) -> str:
        return openai_compatible_client.generate_text(
            provider=provider,
            model=model,
            prompt=prompt,
        )


provider_repository = ProviderRepository()
