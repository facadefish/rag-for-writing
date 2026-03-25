"""
文件功能概述: 知识服务入口，聚合知识库、文档导入与检索路由。
输入输出约定: 输入为知识库管理与检索请求；输出为结构化知识数据与健康状态。
关键业务逻辑说明: 将知识管理全链路统一暴露，支撑写作与审阅的RAG检索能力。
"""

from fastapi import FastAPI

from backend.common.schemas.base import HealthResponse
from backend.knowledge_service.api.documents import router as document_router
from backend.knowledge_service.api.knowledge_bases import router as kb_router
from backend.knowledge_service.api.search import router as search_router

app = FastAPI(title="knowledge-service", version="1.0.0")
app.include_router(kb_router, prefix="/api/v1")
app.include_router(document_router, prefix="/api/v1")
app.include_router(search_router, prefix="/api/v1")


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(service="knowledge-service", status="ok")
