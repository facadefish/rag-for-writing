"""
文件功能概述: 定义审阅服务请求、问题项与响应模型。
输入输出约定: 输入为审阅参数字段；输出为多层问题列表与摘要结构。
关键业务逻辑说明: 统一审阅报告数据契约，便于前端按层展示错误定位与建议。
"""

from pydantic import BaseModel


class ReviewRequest(BaseModel):
    kb_id: str
    content: str
    rule_profile: str = "general"


class ReviewIssue(BaseModel):
    layer: str
    message: str
    suggestion: str
    confidence: float
    offset: int


class ReviewResponse(BaseModel):
    issues: list[ReviewIssue]
    summary: str
