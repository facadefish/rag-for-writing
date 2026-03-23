"""
文件功能概述: 模型中枢服务入口，暴露模型生成与用量查询接口。
输入输出约定: 输入为模型调用相关HTTP请求；输出为生成结果、用量数据与健康状态。
关键业务逻辑说明: 统一模型能力对外出口，承接路由、缓存与计量治理。
"""

from fastapi import FastAPI

from backend.common.schemas.base import HealthResponse
from backend.model_hub.api.models import router as models_router

app = FastAPI(title="model-hub", version="0.1.0")
app.include_router(models_router, prefix="/api/v1")


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(service="model-hub", status="ok")
