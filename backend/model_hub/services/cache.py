"""
文件功能概述: 提供模型输出缓存能力（MVP内存实现）。
输入输出约定: 输入为任务参数与内容；输出为缓存键或缓存命中内容。
关键业务逻辑说明: 对任务类型、提示词与上下文生成稳定哈希键，减少重复调用成本。
"""

from hashlib import sha256


class MemoryCache:
    def __init__(self) -> None:
        self._data: dict[str, str] = {}

    def make_key(self, task_type: str, prompt: str, context: str) -> str:
        return sha256(f"{task_type}|{prompt}|{context}".encode("utf-8")).hexdigest()

    def get(self, key: str) -> str | None:
        return self._data.get(key)

    def set(self, key: str, value: str) -> None:
        self._data[key] = value


cache = MemoryCache()
