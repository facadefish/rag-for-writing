"""
文件功能概述: 定义知识服务的请求与响应数据模型。
输入输出约定: 输入为知识库创建、检索等参数；输出为知识库、导入结果与检索命中结构。
关键业务逻辑说明: 统一模型约束接口字段，降低跨模块数据不一致风险。
"""

from pydantic import BaseModel, Field


class KnowledgeBaseCreate(BaseModel):
    name: str
    category: str = "default"


class KnowledgeBaseOut(BaseModel):
    id: str
    name: str
    category: str
    version: int


class DocumentImportResult(BaseModel):
    document_id: str
    chunk_count: int
    status: str


class SearchRequest(BaseModel):
    kb_id: str
    query: str = Field(min_length=1)
    top_k: int = 5


class SearchHit(BaseModel):
    score: float
    chunk_text: str
    source: str
