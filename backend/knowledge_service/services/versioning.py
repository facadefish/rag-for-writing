"""
文件功能概述: 提供知识库版本递增操作。
输入输出约定: 输入为知识库ID；输出为无返回值的版本更新副作用。
关键业务逻辑说明: 文档导入成功后触发版本号增加，用于前端版本对比与审计追踪。
"""

from backend.knowledge_service.repos.postgres_repo import kb_repo


def bump_kb_version(kb_id: str) -> None:
    kb_repo.bump_version(kb_id)
