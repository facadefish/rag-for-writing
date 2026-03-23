"""
文件功能概述: 提供知识库元数据仓储抽象（MVP内存实现）。
输入输出约定: 输入为知识库元数据或ID；输出为知识库记录、列表或删除结果。
关键业务逻辑说明: 维护知识库版本号与基础信息，为导入与检索流程提供主实体管理能力。
"""

from dataclasses import dataclass
from uuid import uuid4


@dataclass
class KnowledgeBaseRecord:
    id: str
    name: str
    category: str
    version: int


class KnowledgeBaseRepo:
    def __init__(self) -> None:
        self._data: dict[str, KnowledgeBaseRecord] = {}

    def create(self, name: str, category: str) -> KnowledgeBaseRecord:
        record = KnowledgeBaseRecord(id=str(uuid4()), name=name, category=category, version=1)
        self._data[record.id] = record
        return record

    def list(self) -> list[KnowledgeBaseRecord]:
        return list(self._data.values())

    def get(self, kb_id: str) -> KnowledgeBaseRecord | None:
        return self._data.get(kb_id)

    def bump_version(self, kb_id: str) -> None:
        if kb_id in self._data:
            self._data[kb_id].version += 1

    def delete(self, kb_id: str) -> bool:
        return self._data.pop(kb_id, None) is not None


kb_repo = KnowledgeBaseRepo()
