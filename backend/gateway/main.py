"""
文件功能概述: 网关服务入口，提供健康检查与服务路由发现。
输入输出约定: 输入为HTTP请求；输出为服务状态与下游路由映射。
关键业务逻辑说明: 维护统一服务地址映射，作为前端与调用方的路由基准。
"""

from fastapi import FastAPI

from backend.common.schemas.base import HealthResponse

app = FastAPI(title="rag-writing-gateway", version="1.0.0")

SERVICE_ROUTES = {
    "user": "http://user-service:8011",
    "knowledge": "http://knowledge-service:8012",
    "writing": "http://writing-service:8013",
    "review": "http://review-service:8014",
    "model": "http://model-hub:8015",
    "collab": "http://collab-service:8016",
}


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(service="gateway", status="ok")


@app.get("/routes")
def routes() -> dict[str, dict[str, str]]:
    return {"services": SERVICE_ROUTES}
