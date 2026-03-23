"""
文件功能概述: 提供用户列表查询接口。
输入输出约定: 输入为管理员身份请求；输出为用户列表。
关键业务逻辑说明: 通过RBAC依赖限制访问角色，防止普通用户读取全量账号信息。
"""

from fastapi import APIRouter, Depends

from backend.common.security import require_roles
from backend.user_service.models.schemas import UserOut
from backend.user_service.models.store import store

router = APIRouter(prefix="/users", tags=["users"])


@router.get("", response_model=list[UserOut], dependencies=[Depends(require_roles({"admin"}))])
def list_users() -> list[UserOut]:
    users = []
    for user in store.list_users():
        users.append(UserOut(id=user.id, email=user.email, role=user.role))
    return users
