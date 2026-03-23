"""
文件功能概述: 提供审阅规则模板与读取接口。
输入输出约定: 输入为规则模板名称；输出为模板参数字典。
关键业务逻辑说明: 通过预置模板管理不同场景阈值，实现轻量可配置审阅策略。
"""

RULE_PROFILES = {
    "general": {"min_length": 120, "require_terminator": True},
    "academic": {"min_length": 180, "require_terminator": True},
    "business": {"min_length": 140, "require_terminator": True},
}


def get_profile(name: str) -> dict[str, int | bool]:
    return RULE_PROFILES.get(name, RULE_PROFILES["general"])
