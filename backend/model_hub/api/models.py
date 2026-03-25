"""
文件功能概述: 提供模型兼容桥接生成与用量查询API。
输入输出约定: 输入为任务类型、提示词与上下文；输出为生成文本、缓存命中与质量分。
关键业务逻辑说明: 该路由作为兼容桥接入口，内部与OpenAI兼容链路共享统一模型调用能力。
"""

from fastapi import APIRouter

from backend.model_hub.models import GenerateRequest, GenerateResponse
from backend.model_hub.routing.controller.model_routing_controller import model_routing_controller

router = APIRouter(prefix="/models", tags=["models"])


@router.post("/generate", response_model=GenerateResponse)
def generate_text(payload: GenerateRequest) -> GenerateResponse:
    return model_routing_controller.generate(payload)


@router.get("/usage")
def usage() -> list[dict[str, str | int]]:
    return model_routing_controller.usage()
