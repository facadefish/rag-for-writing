"""
文件功能概述: 审阅服务入口，提供三层审阅接口。
输入输出约定: 输入为审阅请求；输出为问题清单与审阅摘要。
关键业务逻辑说明: 聚合审阅路由并统一暴露健康检查，便于网关与运维监控。
"""

from fastapi import FastAPI

from backend.common.schemas.base import HealthResponse
from backend.review_service.api.review import router as review_router

app = FastAPI(title="review-service", version="1.0.0")
app.include_router(review_router, prefix="/api/v1")


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(service="review-service", status="ok")
