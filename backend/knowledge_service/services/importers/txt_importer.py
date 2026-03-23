"""
文件功能概述: TXT 文档文本提取器。
输入输出约定: 输入为TXT二进制内容；输出为UTF-8解码文本。
关键业务逻辑说明: 对非法字符容错解码，避免导入流程因编码异常中断。
"""

def read_txt(data: bytes) -> str:
    return data.decode("utf-8", errors="ignore").strip()
