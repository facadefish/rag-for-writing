"""
文件功能概述: DOCX 文档文本提取器。
输入输出约定: 输入为DOCX二进制内容；输出为段落拼接文本。
关键业务逻辑说明: 按段落抽取文本，保留主要语义结构用于后续RAG处理。
"""

from io import BytesIO

from docx import Document


def read_docx(data: bytes) -> str:
    document = Document(BytesIO(data))
    return "\n".join(paragraph.text for paragraph in document.paragraphs).strip()
