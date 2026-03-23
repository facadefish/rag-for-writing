"""
文件功能概述: 提供风格改写任务提示词构建函数。
输入输出约定: 输入为原文与目标风格；输出为改写指令文本。
关键业务逻辑说明: 在提示词中显式要求事实保持一致，避免风格化改写引入事实漂移。
"""

def build_rewrite_prompt(content: str, style: str) -> str:
    return f"请将以下内容改写为{style}风格，并保持事实一致：\n{content}"
