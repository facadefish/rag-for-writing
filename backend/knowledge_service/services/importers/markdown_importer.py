"""
文件功能概述: Markdown 文档文本提取器。
输入输出约定: 输入为Markdown二进制内容；输出为纯文本内容。
关键业务逻辑说明: 复用TXT解析逻辑，保证MD导入链路简洁且稳定。
"""

from backend.knowledge_service.services.importers.txt_importer import read_txt


def read_markdown(data: bytes) -> str:
    return read_txt(data)
