"""
文件功能概述: 提供用户角色更新接口。
输入输出约定: 输入为邮箱与目标角色；输出为更新后的用户信息。
关键业务逻辑说明: 仅允许管理员执行角色变更，保障权限边界可控。
"""

from pydantic import BaseModel, EmailStr
from fastapi import APIRouter, Depends, HTTPException, status

from backend.common.security import require_roles
from backend.user_service.models.schemas import UserOut
from backend.user_service.models.store import store

router = APIRouter(prefix="/roles", tags=["roles"])


class RoleUpdateRequest(BaseModel):
    email: EmailStr
    role: str


@router.patch("", response_model=UserOut, dependencies=[Depends(require_roles({"admin"}))])
def update_role(payload: RoleUpdateRequest) -> UserOut:
    try:
        user = store.update_role(payload.email, payload.role)
    except ValueError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error)) from error
    return UserOut(id=user.id, email=user.email, role=user.role)
