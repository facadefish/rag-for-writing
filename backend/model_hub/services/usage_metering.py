"""
文件功能概述: 提供模型调用用量统计能力。
输入输出约定: 输入为模型标识与输出文本；输出为统计快照列表。
关键业务逻辑说明: 按模型维度累计调用次数与近似token量，支撑成本监控与优化决策。
"""

from dataclasses import dataclass


@dataclass
class UsageMetric:
    model: str
    calls: int
    tokens: int


class UsageMeter:
    def __init__(self) -> None:
        self._data: dict[str, UsageMetric] = {}

    def record(self, model: str, text: str) -> None:
        metric = self._data.get(model)
        if metric is None:
            metric = UsageMetric(model=model, calls=0, tokens=0)
            self._data[model] = metric
        metric.calls += 1
        metric.tokens += max(1, len(text) // 4)

    def snapshot(self) -> list[UsageMetric]:
        return list(self._data.values())


usage_meter = UsageMeter()
