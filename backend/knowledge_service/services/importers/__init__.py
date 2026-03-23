"""
文件功能概述: 按文件扩展名分发文档解析器。
输入输出约定: 输入为文件名与二进制内容；输出为统一的纯文本内容。
关键业务逻辑说明: 将PDF、DOCX、MD、TXT解析能力统一封装为单入口函数。
"""

from backend.knowledge_service.services.importers.docx_importer import read_docx
from backend.knowledge_service.services.importers.markdown_importer import read_markdown
from backend.knowledge_service.services.importers.pdf_importer import read_pdf
from backend.knowledge_service.services.importers.txt_importer import read_txt


def parse_by_ext(filename: str, data: bytes) -> str:
    lower = filename.lower()
    if lower.endswith(".pdf"):
        return read_pdf(data)
    if lower.endswith(".docx"):
        return read_docx(data)
    if lower.endswith(".md"):
        return read_markdown(data)
    return read_txt(data)
