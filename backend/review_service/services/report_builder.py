"""
文件功能概述: 构建审阅结果报告对象。
输入输出约定: 输入为分层审阅问题列表；输出为统一审阅响应结构。
关键业务逻辑说明: 汇总问题数量与高置信问题数量，生成前端可展示摘要信息。
"""

from backend.review_service.models import ReviewIssue, ReviewResponse


def build_report(issues: list[ReviewIssue]) -> ReviewResponse:
    critical = len([issue for issue in issues if issue.confidence > 0.85])
    summary = f"共识别{len(issues)}项问题，其中高置信问题{critical}项。"
    return ReviewResponse(issues=issues, summary=summary)
