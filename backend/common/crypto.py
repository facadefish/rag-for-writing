"""
文件功能概述: 提供API密钥等敏感文本的对称加解密能力。
输入输出约定: 输入为明文或密文字符串；输出为对应密文或解密后的明文。
关键业务逻辑说明: 对环境变量中的密钥进行归一化，保障Fernet初始化稳定并支持不同输入格式。
"""

import base64
import hashlib

from cryptography.fernet import Fernet

from backend.common.config import settings


def build_fernet() -> Fernet:
    raw = settings.fernet_key.encode("utf-8")
    if len(raw) == 44 and raw.endswith(b"="):
        return Fernet(raw)
    digest = hashlib.sha256(raw).digest()
    normalized = base64.urlsafe_b64encode(digest)
    return Fernet(normalized)


def encrypt_text(plain_text: str) -> str:
    return build_fernet().encrypt(plain_text.encode("utf-8")).decode("utf-8")


def decrypt_text(cipher_text: str) -> str:
    return build_fernet().decrypt(cipher_text.encode("utf-8")).decode("utf-8")
