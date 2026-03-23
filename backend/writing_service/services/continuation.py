"""
文件功能概述: 提供续写任务提示词构建函数。
输入输出约定: 输入为待续写文本；输出为面向模型的续写指令。
关键业务逻辑说明: 强化上下文一致与术语一致约束，降低续写偏题风险。
"""

def build_continuation_prompt(content: str) -> str:
    return f"请在保持逻辑一致与术语一致的前提下继续写作：\n{content}"
