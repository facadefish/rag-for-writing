"""
文件功能概述: 提供向量化与相似度计算工具函数。
输入输出约定: 输入为文本或向量；输出为归一化向量与相似度分值。
关键业务逻辑说明: MVP阶段使用轻量嵌入占位实现，保证RAG链路可运行与可替换。
"""

def fake_embedding(text: str, dimensions: int = 16) -> list[float]:
    values = [0.0] * dimensions
    for index, ch in enumerate(text.encode("utf-8")):
        values[index % dimensions] += float(ch % 31) / 31.0
    norm = sum(v * v for v in values) ** 0.5 or 1.0
    return [v / norm for v in values]


def cosine_similarity(a: list[float], b: list[float]) -> float:
    if len(a) != len(b):
        raise ValueError("向量维度不一致")
    norm_a = sum(x * x for x in a) ** 0.5
    norm_b = sum(y * y for y in b) ** 0.5
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    value = sum(x * y for x, y in zip(a, b, strict=True)) / (norm_a * norm_b)
    return max(-1.0, min(1.0, value))
