"""
文件功能概述: 执行知识库语义检索与排序。
输入输出约定: 输入为知识库ID、查询语句与返回数量；输出为带分数的命中记录列表。
关键业务逻辑说明: 对候选分块进行余弦相似度打分并降序返回TopK结果。
"""

from backend.knowledge_service.repos.qdrant_repo import vector_repo
from backend.knowledge_service.services.embedding import cosine_similarity, fake_embedding


def semantic_search(kb_id: str, query: str, top_k: int) -> list[dict[str, str | float]]:
    if top_k <= 0:
        return []
    query_vector = fake_embedding(query)
    candidates = []
    for item in vector_repo.query(kb_id):
        score = cosine_similarity(query_vector, item.vector)
        candidates.append({"score": score, "chunk_text": item.chunk_text, "source": item.source})
    candidates.sort(key=lambda record: float(record["score"]), reverse=True)
    return candidates[:top_k]
