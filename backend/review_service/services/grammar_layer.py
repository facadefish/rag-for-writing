"""
文件功能概述: 语法纠错层规则执行器。
输入输出约定: 输入为待审阅文本；输出为语法问题列表。
关键业务逻辑说明: 检测连续标点与句末标点缺失，返回定位偏移与修订建议。
"""

from backend.review_service.models import ReviewIssue


def run_grammar_check(content: str) -> list[ReviewIssue]:
    issues: list[ReviewIssue] = []
    if "，，" in content:
        issues.append(
            ReviewIssue(
                layer="grammar",
                message="检测到连续标点",
                suggestion="将连续逗号替换为单个逗号",
                confidence=0.92,
                offset=content.find("，，"),
            )
        )
    if len(content) > 0 and content[-1] not in "。！？.!?":
        issues.append(
            ReviewIssue(
                layer="grammar",
                message="句末缺少结束标点",
                suggestion="补充句末标点",
                confidence=0.86,
                offset=max(0, len(content) - 1),
            )
        )
    return issues
