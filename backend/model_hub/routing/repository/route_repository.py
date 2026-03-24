from backend.common.config import settings
from backend.model_hub.routing.model.entities import RouteDecision


class RouteRepository:
    def resolve(self, task_type: str) -> RouteDecision:
        provider_map = {
            "continuation": settings.model_provider_continuation,
            "rewrite": settings.model_provider_rewrite,
            "outline": settings.model_provider_outline,
            "review": settings.model_provider_review,
        }
        model_map = {
            "continuation": settings.model_name_continuation,
            "rewrite": settings.model_name_rewrite,
            "outline": settings.model_name_outline,
            "review": settings.model_name_review,
        }
        provider = provider_map.get(task_type, settings.model_provider_default)
        model = model_map.get(task_type, settings.model_name_default)
        if provider == "openai":
            legacy_model_map = {
                "continuation": settings.openai_model_continuation,
                "rewrite": settings.openai_model_rewrite,
                "outline": settings.openai_model_outline,
                "review": settings.openai_model_review,
            }
            model = legacy_model_map.get(task_type, settings.openai_model_default)
        return RouteDecision(provider=provider, model=model, task_type=task_type)


route_repository = RouteRepository()
