"""
文件功能概述: 提供任务到模型的路由策略。
输入输出约定: 输入为任务类型字符串；输出为目标模型标识。
关键业务逻辑说明: 通过可维护映射表实现策略解耦，便于后续扩展多提供方路由规则。
"""

from pydantic import BaseModel
from backend.common.config import settings


class ModelRoute(BaseModel):
    provider: str
    model: str


def select_model_route(task_type: str) -> ModelRoute:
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
    return ModelRoute(provider=provider, model=model)


def select_model(task_type: str) -> str:
    return select_model_route(task_type).model
