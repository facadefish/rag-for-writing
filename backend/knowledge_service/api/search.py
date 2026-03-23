"""
文件功能概述: 提供知识库语义检索接口。
输入输出约定: 输入为知识库ID、查询语句与TopK；输出为按相关性排序的命中列表。
关键业务逻辑说明: 基于向量相似度执行语义召回，为写作与审阅提供证据上下文。
"""

from fastapi import APIRouter, Depends

from backend.common.security import require_roles
from backend.knowledge_service.models import SearchHit, SearchRequest
from backend.knowledge_service.services.retrieval import semantic_search

router = APIRouter(prefix="/search", tags=["search"])


@router.post("", response_model=list[SearchHit], dependencies=[Depends(require_roles({"admin", "editor", "reviewer", "viewer"}))])
def search(payload: SearchRequest) -> list[SearchHit]:
    results = semantic_search(payload.kb_id, payload.query, payload.top_k)
    return [SearchHit(**item) for item in results]
