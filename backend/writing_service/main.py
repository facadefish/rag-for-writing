"""
文件功能概述: 写作服务入口，提供知识增强写作接口。
输入输出约定: 输入为写作任务请求；输出为生成文本、引用来源与一致性评分。
关键业务逻辑说明: 聚合写作路由，作为续写、改写与大纲生成能力统一出口。
"""

from fastapi import FastAPI

from backend.common.schemas.base import HealthResponse
from backend.writing_service.api.writing import router as writing_router

app = FastAPI(title="writing-service", version="0.1.0")
app.include_router(writing_router, prefix="/api/v1")


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(service="writing-service", status="ok")
