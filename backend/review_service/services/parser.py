"""
文件功能概述: 提供审阅前文本规范化解析函数。
输入输出约定: 输入为原始文本；输出为按行切分后的文本片段列表。
关键业务逻辑说明: 清理空白行并保底返回非空片段，避免后续审阅层空输入异常。
"""

def parse_text(content: str) -> list[str]:
    lines = [line.strip() for line in content.splitlines() if line.strip()]
    return lines if lines else [content]
