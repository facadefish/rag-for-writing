"""
文件功能概述: 定义用户服务请求与响应数据模型。
输入输出约定: 输入为HTTP请求体字段；输出为统一结构化响应模型。
关键业务逻辑说明: 通过Pydantic约束字段格式与最小长度，提前拦截非法输入。
"""

from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)
    role: str = "viewer"


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserOut(BaseModel):
    id: str
    email: EmailStr
    role: str
