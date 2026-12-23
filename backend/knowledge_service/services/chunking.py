"""
文件功能概述: 提供文档文本分块能力。
输入输出约定: 输入为原始文本、分块长度与重叠长度；输出为文本块列表。
关键业务逻辑说明: 采用固定窗口+重叠策略，降低上下文割裂并提升检索召回质量。
"""

def split_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    if chunk_size <= 0:
        raise ValueError("chunk_size 必须大于 0")
    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap 必须满足 0 <= overlap < chunk_size")
    chunks: list[str] = []
    start = 0
    if not text:
        return chunks
    while start < len(text):
        end = min(len(text), start + chunk_size)
        chunks.append(text[start:end])
        if end == len(text):
            break
        start = max(0, end - overlap)
    return chunks
