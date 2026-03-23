"""
文件功能概述: 用户服务入口，聚合认证、用户管理与角色管理路由。
输入输出约定: 输入为用户管理相关HTTP请求；输出为认证令牌、用户信息与健康状态。
关键业务逻辑说明: 将认证与RBAC管理能力统一暴露在 user-service 下，便于网关编排。
"""

from fastapi import FastAPI

from backend.common.schemas.base import HealthResponse
from backend.user_service.api.auth import router as auth_router
from backend.user_service.api.roles import router as roles_router
from backend.user_service.api.users import router as users_router

app = FastAPI(title="user-service", version="0.1.0")
app.include_router(auth_router, prefix="/api/v1")
app.include_router(users_router, prefix="/api/v1")
app.include_router(roles_router, prefix="/api/v1")


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(service="user-service", status="ok")
