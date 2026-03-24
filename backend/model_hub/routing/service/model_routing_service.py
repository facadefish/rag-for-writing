from backend.model_hub.services.quality_eval import score_output
from backend.model_hub.routing.middleware.builtins import latency_record_middleware, prompt_normalize_middleware
from backend.model_hub.routing.middleware.chain import MiddlewareChain
from backend.model_hub.routing.model.entities import GenerationContext, GenerationResult, RouteDecision
from backend.model_hub.routing.repository.cache_repository import cache_repository
from backend.model_hub.routing.repository.metrics_repository import metrics_repository
from backend.model_hub.routing.repository.provider_repository import provider_repository
from backend.model_hub.routing.repository.route_repository import route_repository


class ModelRoutingService:
    def __init__(self) -> None:
        self._chain = MiddlewareChain([prompt_normalize_middleware, latency_record_middleware])

    def select_route(self, task_type: str) -> RouteDecision:
        return route_repository.resolve(task_type)

    def generate(self, task_type: str, prompt: str, context: str) -> GenerationResult:
        route = self.select_route(task_type)
        cache_key = cache_repository.build_key(task_type, route.provider, route.model, prompt, context)
        cached = cache_repository.get(cache_key)
        if cached is not None:
            return GenerationResult(
                provider=route.provider,
                model=route.model,
                content=cached,
                cached=True,
                quality_score=score_output(cached),
            )
        generation_context = GenerationContext(
            task_type=task_type,
            prompt=prompt,
            context=context,
            route=route,
            prompt_with_context=prompt,
            cache_key=cache_key,
        )

        def terminal(ctx: GenerationContext) -> str:
            return provider_repository.generate(ctx.route.provider, ctx.route.model, ctx.task_type, ctx.prompt_with_context)

        content = self._chain.run(generation_context, terminal)
        cache_repository.set(cache_key, content)
        metrics_repository.record(route.provider, route.model, content)
        return GenerationResult(
            provider=route.provider,
            model=route.model,
            content=content,
            cached=False,
            quality_score=score_output(content),
        )

    def usage(self) -> list[dict[str, str | int]]:
        return metrics_repository.list_usage()


model_routing_service = ModelRoutingService()
