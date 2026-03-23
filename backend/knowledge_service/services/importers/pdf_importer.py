"""
文件功能概述: PDF 文档文本提取器。
输入输出约定: 输入为PDF二进制内容；输出为拼接后的纯文本。
关键业务逻辑说明: 逐页抽取文本并合并，保证导入后可参与分块与检索。
"""

from io import BytesIO

from PyPDF2 import PdfReader


def read_pdf(data: bytes) -> str:
    reader = PdfReader(BytesIO(data))
    texts = []
    for page in reader.pages:
        texts.append(page.extract_text() or "")
    return "\n".join(texts).strip()
