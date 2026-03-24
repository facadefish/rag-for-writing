from backend.model_hub.services.cache import cache


class CacheRepository:
    def build_key(self, task_type: str, provider: str, model: str, prompt: str, context: str) -> str:
        return cache.make_key(task_type, f"{provider}:{model}|{prompt}", context)

    def get(self, key: str) -> str | None:
        return cache.get(key)

    def set(self, key: str, value: str) -> None:
        cache.set(key, value)


cache_repository = CacheRepository()
