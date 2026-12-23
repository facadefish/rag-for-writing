"""
文件功能概述: 内容增强层规则执行器。
输入输出约定: 输入为待审阅文本；输出为信息完整性与逻辑性问题列表。
关键业务逻辑说明: 从长度与连接词覆盖角度识别信息密度不足和逻辑表达薄弱问题。
"""

from backend.review_service.models import ReviewIssue


def run_enhancement_check(content: str, min_length: int = 120) -> list[ReviewIssue]:
    issues: list[ReviewIssue] = []
    if len(content) < min_length:
        issues.append(
            ReviewIssue(
                layer="enhancement",
                message="内容信息密度较低",
                suggestion="增加背景、论据和可量化信息",
                confidence=0.81,
                offset=0,
            )
        )
    if "首先" not in content and "第一" not in content:
        issues.append(
            ReviewIssue(
                layer="enhancement",
                message="逻辑连接词不足",
                suggestion="增加分层连接词以提升逻辑清晰度",
                confidence=0.74,
                offset=0,
            )
        )
    return issues
