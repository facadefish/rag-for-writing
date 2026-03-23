"""
文件功能概述: 提供知识库CRUD接口。
输入输出约定: 输入为知识库创建参数与ID；输出为知识库元数据或删除结果。
关键业务逻辑说明: 在RBAC保护下维护知识库生命周期，并为版本化文档管理提供容器。
"""

from fastapi import APIRouter, Depends, HTTPException, status

from backend.common.security import require_roles
from backend.knowledge_service.models import KnowledgeBaseCreate, KnowledgeBaseOut
from backend.knowledge_service.repos.postgres_repo import kb_repo

router = APIRouter(prefix="/knowledge-bases", tags=["knowledge-bases"])


@router.post("", response_model=KnowledgeBaseOut, dependencies=[Depends(require_roles({"admin", "editor"}))])
def create_knowledge_base(payload: KnowledgeBaseCreate) -> KnowledgeBaseOut:
    kb = kb_repo.create(name=payload.name, category=payload.category)
    return KnowledgeBaseOut(id=kb.id, name=kb.name, category=kb.category, version=kb.version)


@router.get("", response_model=list[KnowledgeBaseOut], dependencies=[Depends(require_roles({"admin", "editor", "reviewer", "viewer"}))])
def list_knowledge_bases() -> list[KnowledgeBaseOut]:
    return [KnowledgeBaseOut(id=kb.id, name=kb.name, category=kb.category, version=kb.version) for kb in kb_repo.list()]


@router.delete("/{kb_id}", dependencies=[Depends(require_roles({"admin"}))])
def delete_knowledge_base(kb_id: str) -> dict[str, str]:
    if not kb_repo.delete(kb_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Knowledge base not found")
    return {"status": "deleted"}
