"""
文件功能概述: 提供模型生成与用量查询API。
输入输出约定: 输入为任务类型、提示词与上下文；输出为生成文本、缓存命中与质量分。
关键业务逻辑说明: 执行模型选择、缓存优先、调用提供方、质量评估与用量记录。
"""

from fastapi import APIRouter

from backend.model_hub.models import GenerateRequest, GenerateResponse
from backend.model_hub.services.cache import cache
from backend.model_hub.services.inference import generate_by_route
from backend.model_hub.services.quality_eval import score_output
from backend.model_hub.services.router import select_model_route
from backend.model_hub.services.usage_metering import usage_meter

router = APIRouter(prefix="/models", tags=["models"])


@router.post("/generate", response_model=GenerateResponse)
def generate_text(payload: GenerateRequest) -> GenerateResponse:
    route = select_model_route(payload.task_type)
    prompt = f"{payload.prompt}\n\n上下文:\n{payload.context}"
    key = cache.make_key(payload.task_type, f"{route.provider}:{route.model}|{payload.prompt}", payload.context)
    cached = cache.get(key)
    if cached is not None:
        return GenerateResponse(
            provider=route.provider,
            model=route.model,
            content=cached,
            cached=True,
            quality_score=score_output(cached),
        )
    content = generate_by_route(route, payload.task_type, prompt)
    cache.set(key, content)
    usage_meter.record(f"{route.provider}:{route.model}", content)
    return GenerateResponse(
        provider=route.provider,
        model=route.model,
        content=content,
        cached=False,
        quality_score=score_output(content),
    )


@router.get("/usage")
def usage() -> list[dict[str, str | int]]:
    return [{"model": metric.model, "calls": metric.calls, "tokens": metric.tokens} for metric in usage_meter.snapshot()]
