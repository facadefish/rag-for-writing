"""
文件功能概述: 提供注册与登录接口并签发访问令牌。
输入输出约定: 输入为注册/登录请求体；输出为Bearer访问令牌。
关键业务逻辑说明: 注册时写入用户存储并做密码哈希，登录时校验密码后统一发放JWT。
"""

from fastapi import APIRouter, HTTPException, status

from backend.common.security import create_access_token, hash_password, verify_password
from backend.user_service.models.schemas import LoginRequest, RegisterRequest, TokenResponse
from backend.user_service.models.store import store

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=TokenResponse)
def register(payload: RegisterRequest) -> TokenResponse:
    try:
        user = store.create_user(
            email=payload.email,
            password_hash=hash_password(payload.password),
            role=payload.role,
        )
    except ValueError as error:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(error)) from error
    token = create_access_token(user.id, user.role)
    return TokenResponse(access_token=token)


@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest) -> TokenResponse:
    user = store.get_by_email(payload.email)
    if user is None or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    token = create_access_token(user.id, user.role)
    return TokenResponse(access_token=token)
