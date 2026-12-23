"""
文件功能概述: 提供配置校验CLI入口并输出分层配置校验结果。
输入输出约定: 输入为当前工程配置文件与环境变量；输出为成功报告或详细错误信息。
关键业务逻辑说明: 复用统一配置加载链路，保障运行前可独立验证配置有效性。
"""

from __future__ import annotations

import json
import sys

from backend.common.config import ConfigValidationException, get_settings

SENSITIVE_KEYS = {
    "postgres_password",
    "jwt_secret",
    "fernet_key",
    "openai_api_key",
    "deepseek_api_key",
    "glm_api_key",
    "kimi_api_key",
    "claude_api_key",
}
SENSITIVE_KEY_SUFFIXES = ("_api_key", "_secret", "_key", "password")


def _is_sensitive_key(key: str) -> bool:
    lowered = key.lower()
    return lowered in SENSITIVE_KEYS or lowered.endswith(SENSITIVE_KEY_SUFFIXES)


def _mask_payload(payload: dict[str, object]) -> dict[str, object]:
    masked: dict[str, object] = {}
    for key, value in payload.items():
        if _is_sensitive_key(key) and isinstance(value, str) and value:
            if len(value) <= 8:
                masked[key] = "****"
            else:
                masked[key] = f"{value[:2]}***{value[-2:]}"
        else:
            masked[key] = value
    return masked


def main() -> int:
    try:
        payload = get_settings().model_dump(mode="json")
    except ConfigValidationException as error:
        print("配置校验失败", file=sys.stderr)
        print(str(error), file=sys.stderr)
        return 1
    print("配置校验通过")
    print(json.dumps(_mask_payload(payload), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
