from time import perf_counter

from backend.model_hub.routing.middleware.chain import MiddlewareHandler
from backend.model_hub.routing.model.entities import GenerationContext


def prompt_normalize_middleware(context: GenerationContext, next_handler: MiddlewareHandler) -> str:
    prompt = context.prompt.strip()
    extra_context = context.context.strip()
    if extra_context:
        context.prompt_with_context = f"{prompt}\n\n上下文:\n{extra_context}"
    else:
        context.prompt_with_context = prompt
    return next_handler(context)


def latency_record_middleware(context: GenerationContext, next_handler: MiddlewareHandler) -> str:
    started = perf_counter()
    content = next_handler(context)
    elapsed_ms = (perf_counter() - started) * 1000
    context.metadata["latency_ms"] = round(elapsed_ms, 2)
    return content
