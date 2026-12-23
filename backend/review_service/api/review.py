"""
文件功能概述: 提供文档三层审阅主接口。
输入输出约定: 输入为知识库ID、内容与规则模板；输出为审阅问题列表与摘要。
关键业务逻辑说明: 按语法层、知识层、增强层顺序执行检查并汇总为可视化报告结构。
"""

from fastapi import APIRouter, Depends

from backend.common.security import require_roles
from backend.review_service.models import ReviewIssue, ReviewRequest, ReviewResponse
from backend.review_service.services.enhancement_layer import run_enhancement_check
from backend.review_service.services.grammar_layer import run_grammar_check
from backend.review_service.services.knowledge_layer import run_knowledge_check
from backend.review_service.services.report_builder import build_report
from backend.review_service.services.rules_engine import get_profile

router = APIRouter(prefix="/review", tags=["review"])


def _dedupe_issues(issues: list[ReviewIssue]) -> list[ReviewIssue]:
    seen: set[tuple[str, str, int]] = set()
    unique: list[ReviewIssue] = []
    for issue in issues:
        key = (issue.layer, issue.message, issue.offset)
        if key in seen:
            continue
        seen.add(key)
        unique.append(issue)
    return unique


@router.post("", response_model=ReviewResponse, dependencies=[Depends(require_roles({"admin", "editor", "reviewer"}))])
def review(payload: ReviewRequest) -> ReviewResponse:
    profile = get_profile(payload.rule_profile)
    min_length = int(profile.get("min_length", 120))
    issues = []
    issues.extend(run_grammar_check(payload.content))
    issues.extend(run_knowledge_check(payload.kb_id, payload.content))
    issues.extend(run_enhancement_check(payload.content, min_length=min_length))
    return build_report(_dedupe_issues(issues))
