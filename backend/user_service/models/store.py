"""
文件功能概述: 提供用户数据的内存存储实现。
输入输出约定: 输入为用户字段与查询条件；输出为用户记录或记录集合。
关键业务逻辑说明: 以邮箱为唯一键管理用户，支持创建、查询与角色更新等基础操作。
"""

from collections.abc import Iterable
from dataclasses import dataclass
from uuid import uuid4


@dataclass
class UserRecord:
    id: str
    email: str
    password_hash: str
    role: str


class UserStore:
    def __init__(self) -> None:
        self._users_by_email: dict[str, UserRecord] = {}

    def create_user(self, email: str, password_hash: str, role: str) -> UserRecord:
        if email in self._users_by_email:
            raise ValueError("User already exists")
        record = UserRecord(id=str(uuid4()), email=email, password_hash=password_hash, role=role)
        self._users_by_email[email] = record
        return record

    def get_by_email(self, email: str) -> UserRecord | None:
        return self._users_by_email.get(email)

    def list_users(self) -> Iterable[UserRecord]:
        return self._users_by_email.values()

    def update_role(self, email: str, role: str) -> UserRecord:
        record = self.get_by_email(email)
        if record is None:
            raise ValueError("User not found")
        record.role = role
        return record


store = UserStore()
