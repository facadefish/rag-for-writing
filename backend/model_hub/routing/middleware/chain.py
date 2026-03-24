from collections.abc import Callable

from backend.model_hub.routing.model.entities import GenerationContext


MiddlewareHandler = Callable[[GenerationContext], str]
Middleware = Callable[[GenerationContext, MiddlewareHandler], str]


class MiddlewareChain:
    def __init__(self, middlewares: list[Middleware] | None = None) -> None:
        self.middlewares = middlewares or []

    def run(self, context: GenerationContext, terminal: MiddlewareHandler) -> str:
        def build(index: int) -> MiddlewareHandler:
            if index >= len(self.middlewares):
                return terminal
            middleware = self.middlewares[index]

            def handler(ctx: GenerationContext) -> str:
                return middleware(ctx, build(index + 1))

            return handler

        return build(0)(context)
