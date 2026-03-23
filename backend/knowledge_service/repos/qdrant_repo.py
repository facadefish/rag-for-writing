"""
文件功能概述: 提供向量存储仓储抽象（MVP内存实现）。
输入输出约定: 输入为分块记录或知识库ID；输出为写入结果或对应分块集合。
关键业务逻辑说明: 通过统一仓储接口屏蔽底层存储细节，便于后续切换真实Qdrant实现。
"""

from dataclasses import dataclass


@dataclass
class ChunkRecord:
    kb_id: str
    document_id: str
    chunk_text: str
    vector: list[float]
    source: str


class VectorRepo:
    def __init__(self) -> None:
        self._chunks: list[ChunkRecord] = []

    def upsert(self, records: list[ChunkRecord]) -> None:
        self._chunks.extend(records)

    def query(self, kb_id: str) -> list[ChunkRecord]:
        return [item for item in self._chunks if item.kb_id == kb_id]


vector_repo = VectorRepo()
