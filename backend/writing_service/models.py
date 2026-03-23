"""
文件功能概述: 定义写作服务请求与响应模型。
输入输出约定: 输入为写作参数字段；输出为生成结果结构。
关键业务逻辑说明: 统一封装写作输出中的引用与一致性分，支持前端直接展示。
"""

from pydantic import BaseModel


class WritingRequest(BaseModel):
    kb_id: str
    content: str
    task_type: str
    style: str = "academic"


class WritingResponse(BaseModel):
    output: str
    citations: list[str]
    consistency_score: float
