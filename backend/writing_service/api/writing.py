"""
文件功能概述: 提供基于知识库的写作生成接口。
输入输出约定: 输入为知识库ID、任务类型、原始内容；输出为生成内容、引用来源与一致性评分。
关键业务逻辑说明: 先检索证据再构建提示词，随后调用模型并计算知识一致性分值。
"""

from fastapi import APIRouter, Depends

from backend.common.security import require_roles
from backend.knowledge_service.services.retrieval import semantic_search
from backend.model_hub.services.inference import generate_by_route
from backend.model_hub.services.router import select_model_route
from backend.writing_service.models import WritingRequest, WritingResponse
from backend.writing_service.services.assistant_tools import build_outline_prompt, extract_citation_sources
from backend.writing_service.services.continuation import build_continuation_prompt
from backend.writing_service.services.knowledge_guard import estimate_consistency
from backend.writing_service.services.style_rewrite import build_rewrite_prompt

router = APIRouter(prefix="/writing", tags=["writing"])


@router.post("", response_model=WritingResponse, dependencies=[Depends(require_roles({"admin", "editor", "reviewer"}))])
def write(payload: WritingRequest) -> WritingResponse:
    hits = semantic_search(payload.kb_id, payload.content, 5)
    evidence_texts = [str(item["chunk_text"]) for item in hits]
    context = "\n".join(evidence_texts[:3])
    if payload.task_type == "continuation":
        prompt = build_continuation_prompt(payload.content)
    elif payload.task_type == "rewrite":
        prompt = build_rewrite_prompt(payload.content, payload.style)
    elif payload.task_type == "outline":
        prompt = build_outline_prompt(payload.content)
    else:
        prompt = payload.content
    full_prompt = f"{prompt}\n\n参考知识:\n{context}"
    route = select_model_route(payload.task_type)
    generated = generate_by_route(route, payload.task_type, full_prompt)
    citations = extract_citation_sources(hits)
    consistency_score = estimate_consistency(generated, evidence_texts)
    return WritingResponse(output=generated, citations=citations, consistency_score=consistency_score)
