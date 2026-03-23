"""
文件功能概述: 知识验证层规则执行器。
输入输出约定: 输入为知识库ID与待审阅文本；输出为知识一致性问题列表。
关键业务逻辑说明: 基于检索命中与相似度阈值判断内容可证实性并给出改进建议。
"""

from backend.knowledge_service.services.retrieval import semantic_search
from backend.review_service.models import ReviewIssue


def run_knowledge_check(kb_id: str, content: str) -> list[ReviewIssue]:
    hits = semantic_search(kb_id, content, 3)
    if not hits:
        return [
            ReviewIssue(
                layer="knowledge",
                message="未检索到相关知识证据",
                suggestion="补充可验证来源或更新知识库",
                confidence=0.72,
                offset=0,
            )
        ]
    top_score = float(hits[0]["score"])
    if top_score < 0.35:
        return [
            ReviewIssue(
                layer="knowledge",
                message="内容与知识库关联度偏低",
                suggestion="增加术语与事实锚点，提升可追溯性",
                confidence=0.79,
                offset=0,
            )
        ]
    return []
