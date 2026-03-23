"""
文件功能概述: OpenAI 提供方适配器，封装模型调用细节。
输入输出约定: 输入为模型名与提示词；输出为模型生成文本。
关键业务逻辑说明: 当未配置API Key时返回mock结果，保障离线开发链路可持续运行。
"""

from backend.model_hub.services.providers import invoke_adapter
from backend.model_hub.services.providers.base import AdapterRequest


def generate(model: str, prompt: str) -> str:
    return invoke_adapter(
        AdapterRequest(
            provider="openai",
            model=model,
            prompt=prompt,
            task_type="legacy",
        )
    )
