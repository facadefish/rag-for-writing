"""
文件功能概述: 模型中枢服务入口，暴露统一模型调用协议。
输入输出约定: 输入为OpenAI兼容请求与兼容桥接请求；输出为标准化模型响应、用量数据与健康状态。
关键业务逻辑说明: 统一挂载 `/v1` OpenAI兼容端点与 `/api/v1/models/*` 协议桥接端点。
"""

from fastapi import FastAPI

from backend.common.schemas.base import HealthResponse
from backend.model_hub.api.models import router as models_router
from backend.model_hub.api.openai_compat import router as openai_compat_router

app = FastAPI(title="model-hub", version="0.1.0")
app.include_router(models_router, prefix="/api/v1")
app.include_router(openai_compat_router)


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(service="model-hub", status="ok")
