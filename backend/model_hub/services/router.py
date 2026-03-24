"""
文件功能概述: 提供任务到模型的路由策略。
输入输出约定: 输入为任务类型字符串；输出为目标模型标识。
关键业务逻辑说明: 通过可维护映射表实现策略解耦，便于后续扩展多提供方路由规则。
"""

from pydantic import BaseModel
from backend.model_hub.routing.repository.route_repository import route_repository


class ModelRoute(BaseModel):
    provider: str
    model: str


def select_model_route(task_type: str) -> ModelRoute:
    route = route_repository.resolve(task_type)
    return ModelRoute(provider=route.provider, model=route.model)


def select_model(task_type: str) -> str:
    return select_model_route(task_type).model
