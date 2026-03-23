"""
文件功能概述: 提供分层配置加载、参数校验与错误恢复建议能力。
输入输出约定: 输入为默认配置、环境配置、环境变量与用户配置；输出为已校验的 Settings 实例。
关键业务逻辑说明: 按默认<环境<环境变量<用户配置顺序合并，确保用户自定义配置最高优先级。
"""

from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path
from typing import Any

import yaml
from dotenv import dotenv_values
from pydantic import BaseModel, ConfigDict, Field, HttpUrl, ValidationError, field_validator


class ConfigValidationException(Exception):
    def __init__(self, message: str, details: list[str] | None = None) -> None:
        self.message = message
        self.details = details or []
        super().__init__(self.__str__())

    def __str__(self) -> str:
        if not self.details:
            return self.message
        return f"{self.message}\n" + "\n".join(self.details)


class Settings(BaseModel):
    model_config = ConfigDict(extra="forbid", protected_namespaces=())

    app_name: str = "rag-for-writing"
    app_env: str = "development"
    log_level: str = "INFO"

    postgres_host: str = "localhost"
    postgres_port: int = Field(default=5432, ge=1, le=65535)
    postgres_db: str = "ragwriting"
    postgres_user: str = "raguser"
    postgres_password: str = "ragpass"

    redis_host: str = "localhost"
    redis_port: int = Field(default=6379, ge=1, le=65535)

    qdrant_host: str = "localhost"
    qdrant_port: int = Field(default=6333, ge=1, le=65535)

    jwt_secret: str = "change_me_jwt_secret"
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = Field(default=120, ge=5, le=1440)

    fernet_key: str = "change_me_fernet_key"

    openai_api_key: str = ""
    openai_base_url: HttpUrl = "https://api.openai.com/v1"
    openai_model_default: str = "gpt-4o-mini"
    openai_model_continuation: str = "gpt-4o-mini"
    openai_model_rewrite: str = "gpt-4o-mini"
    openai_model_outline: str = "gpt-4o-mini"
    openai_model_review: str = "gpt-4o-mini"

    deepseek_api_key: str = ""
    deepseek_base_url: HttpUrl = "https://api.deepseek.com/v1"
    glm_api_key: str = ""
    glm_base_url: HttpUrl = "https://open.bigmodel.cn/api/paas/v4"
    kimi_api_key: str = ""
    kimi_base_url: HttpUrl = "https://api.moonshot.cn/v1"
    claude_api_key: str = ""
    claude_base_url: HttpUrl = "https://api.anthropic.com/v1"

    model_provider_default: str = "openai"
    model_provider_continuation: str = "openai"
    model_provider_rewrite: str = "openai"
    model_provider_outline: str = "openai"
    model_provider_review: str = "openai"

    model_name_default: str = "gpt-4o-mini"
    model_name_continuation: str = "gpt-4o-mini"
    model_name_rewrite: str = "gpt-4o-mini"
    model_name_outline: str = "gpt-4o-mini"
    model_name_review: str = "gpt-4o-mini"

    model_request_timeout_seconds: int = Field(default=60, ge=5, le=300)
    model_max_retries: int = Field(default=2, ge=0, le=5)
    model_retry_backoff_seconds: float = Field(default=1.0, ge=0.1, le=10.0)

    gateway_port: int = Field(default=8000, ge=1, le=65535)
    frontend_port: int = Field(default=5173, ge=1, le=65535)

    config_user_file: str = "config/user.override.yaml"

    @field_validator("app_env")
    @classmethod
    def validate_app_env(cls, value: str) -> str:
        allowed = {"development", "test", "production"}
        if value not in allowed:
            raise ValueError(f"必须是 {sorted(allowed)} 之一")
        return value

    @field_validator("log_level")
    @classmethod
    def validate_log_level(cls, value: str) -> str:
        allowed = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}
        if value.upper() not in allowed:
            raise ValueError(f"必须是 {sorted(allowed)} 之一")
        return value.upper()

    @field_validator("jwt_algorithm")
    @classmethod
    def validate_jwt_algorithm(cls, value: str) -> str:
        allowed = {"HS256", "HS384", "HS512"}
        if value not in allowed:
            raise ValueError(f"必须是 {sorted(allowed)} 之一")
        return value

    @field_validator("fernet_key")
    @classmethod
    def validate_fernet_key(cls, value: str) -> str:
        if not value or len(value.strip()) < 8:
            raise ValueError("长度至少8字符，且不能是空字符串")
        return value

    @field_validator("jwt_secret")
    @classmethod
    def validate_jwt_secret(cls, value: str) -> str:
        if not value or len(value.strip()) < 12:
            raise ValueError("长度至少12字符，建议使用高强度随机值")
        return value

    @field_validator("openai_api_key")
    @classmethod
    def validate_openai_api_key(cls, value: str, info: Any) -> str:
        app_env = info.data.get("app_env", "development")
        provider_default = info.data.get("model_provider_default", "openai")
        if app_env == "production" and provider_default == "openai" and not value:
            raise ValueError("生产环境必须设置 OPENAI_API_KEY")
        return value

    @field_validator(
        "openai_model_default",
        "openai_model_continuation",
        "openai_model_rewrite",
        "openai_model_outline",
        "openai_model_review",
    )
    @classmethod
    def validate_openai_models(cls, value: str) -> str:
        if not value or not value.strip():
            raise ValueError("模型名称不能为空")
        return value.strip()

    @field_validator(
        "model_provider_default",
        "model_provider_continuation",
        "model_provider_rewrite",
        "model_provider_outline",
        "model_provider_review",
    )
    @classmethod
    def validate_model_provider(cls, value: str) -> str:
        allowed = {"openai", "deepseek", "glm", "kimi", "claude"}
        normalized = value.strip().lower()
        if normalized not in allowed:
            raise ValueError(f"必须是 {sorted(allowed)} 之一")
        return normalized

    @field_validator(
        "model_name_default",
        "model_name_continuation",
        "model_name_rewrite",
        "model_name_outline",
        "model_name_review",
    )
    @classmethod
    def validate_model_name(cls, value: str) -> str:
        if not value or not value.strip():
            raise ValueError("模型名称不能为空")
        return value.strip()


ROOT_DIR = Path(__file__).resolve().parents[2]
CONFIG_DIR = ROOT_DIR / "config"
DEFAULT_CONFIG_FILE = CONFIG_DIR / "default.yaml"
ENV_CONFIG_FILE_TEMPLATE = CONFIG_DIR / "{app_env}.yaml"
ENV_FILE = ROOT_DIR / ".env"

ENV_TO_FIELD_MAP = {
    "APP_NAME": "app_name",
    "APP_ENV": "app_env",
    "LOG_LEVEL": "log_level",
    "POSTGRES_HOST": "postgres_host",
    "POSTGRES_PORT": "postgres_port",
    "POSTGRES_DB": "postgres_db",
    "POSTGRES_USER": "postgres_user",
    "POSTGRES_PASSWORD": "postgres_password",
    "REDIS_HOST": "redis_host",
    "REDIS_PORT": "redis_port",
    "QDRANT_HOST": "qdrant_host",
    "QDRANT_PORT": "qdrant_port",
    "JWT_SECRET": "jwt_secret",
    "JWT_ALGORITHM": "jwt_algorithm",
    "JWT_EXPIRE_MINUTES": "jwt_expire_minutes",
    "FERNET_KEY": "fernet_key",
    "OPENAI_API_KEY": "openai_api_key",
    "OPENAI_BASE_URL": "openai_base_url",
    "OPENAI_MODEL_DEFAULT": "openai_model_default",
    "OPENAI_MODEL_CONTINUATION": "openai_model_continuation",
    "OPENAI_MODEL_REWRITE": "openai_model_rewrite",
    "OPENAI_MODEL_OUTLINE": "openai_model_outline",
    "OPENAI_MODEL_REVIEW": "openai_model_review",
    "DEEPSEEK_API_KEY": "deepseek_api_key",
    "DEEPSEEK_BASE_URL": "deepseek_base_url",
    "GLM_API_KEY": "glm_api_key",
    "GLM_BASE_URL": "glm_base_url",
    "KIMI_API_KEY": "kimi_api_key",
    "KIMI_BASE_URL": "kimi_base_url",
    "CLAUDE_API_KEY": "claude_api_key",
    "CLAUDE_BASE_URL": "claude_base_url",
    "MODEL_PROVIDER_DEFAULT": "model_provider_default",
    "MODEL_PROVIDER_CONTINUATION": "model_provider_continuation",
    "MODEL_PROVIDER_REWRITE": "model_provider_rewrite",
    "MODEL_PROVIDER_OUTLINE": "model_provider_outline",
    "MODEL_PROVIDER_REVIEW": "model_provider_review",
    "MODEL_NAME_DEFAULT": "model_name_default",
    "MODEL_NAME_CONTINUATION": "model_name_continuation",
    "MODEL_NAME_REWRITE": "model_name_rewrite",
    "MODEL_NAME_OUTLINE": "model_name_outline",
    "MODEL_NAME_REVIEW": "model_name_review",
    "MODEL_REQUEST_TIMEOUT_SECONDS": "model_request_timeout_seconds",
    "MODEL_MAX_RETRIES": "model_max_retries",
    "MODEL_RETRY_BACKOFF_SECONDS": "model_retry_backoff_seconds",
    "GATEWAY_PORT": "gateway_port",
    "FRONTEND_PORT": "frontend_port",
    "CONFIG_USER_FILE": "config_user_file",
}


def _read_yaml_file(file_path: Path, required: bool = False) -> dict[str, Any]:
    if not file_path.exists():
        if required:
            raise ConfigValidationException(
                message=f"缺少必需配置文件: {file_path}",
                details=["建议: 检查仓库中的 config/default.yaml 是否存在并且可读。"],
            )
        return {}
    try:
        content = yaml.safe_load(file_path.read_text(encoding="utf-8"))
    except Exception as error:
        raise ConfigValidationException(
            message=f"配置文件解析失败: {file_path}",
            details=[f"错误: {error}", "建议: 检查YAML缩进、冒号格式和数据类型是否正确。"],
        ) from error
    if content is None:
        return {}
    if not isinstance(content, dict):
        raise ConfigValidationException(
            message=f"配置文件格式无效: {file_path}",
            details=["建议: 顶层必须是键值映射结构，例如 key: value。"],
        )
    return content


def _load_env_values() -> dict[str, str]:
    file_values = {k: v for k, v in dotenv_values(ENV_FILE).items() if v is not None}
    process_values = {k: v for k, v in os.environ.items() if k in ENV_TO_FIELD_MAP}
    merged = {}
    merged.update(file_values)
    merged.update(process_values)
    return merged


def _build_env_config(env_values: dict[str, str]) -> dict[str, Any]:
    config: dict[str, Any] = {}
    for env_key, field_name in ENV_TO_FIELD_MAP.items():
        if env_key in env_values:
            config[field_name] = env_values[env_key]
    return config


def _merge_layers(*layers: dict[str, Any]) -> dict[str, Any]:
    merged: dict[str, Any] = {}
    for layer in layers:
        merged.update(layer)
    return merged


def _validate_settings(payload: dict[str, Any]) -> Settings:
    try:
        return Settings(**payload)
    except ValidationError as error:
        details = []
        for issue in error.errors():
            location = ".".join(str(item) for item in issue.get("loc", []))
            message = issue.get("msg", "未知错误")
            details.append(f"- 参数 `{location}` 无效: {message}")
        details.append("- 恢复建议: 先使用 `.env.example` 与 `config/*.yaml` 默认值，再逐项覆盖。")
        details.append("- 恢复建议: 可执行 `python -m backend.common.config_validator` 查看详细校验结果。")
        raise ConfigValidationException("配置参数校验失败", details) from error


def load_settings() -> Settings:
    default_layer = _read_yaml_file(DEFAULT_CONFIG_FILE, required=True)
    env_values = _load_env_values()
    app_env = env_values.get("APP_ENV", default_layer.get("app_env", "development"))
    env_file = Path(str(ENV_CONFIG_FILE_TEMPLATE).format(app_env=app_env))
    env_layer = _read_yaml_file(env_file, required=False)
    env_var_layer = _build_env_config(env_values)
    config_user_file = env_values.get("CONFIG_USER_FILE", default_layer.get("config_user_file", "config/user.override.yaml"))
    user_file_path = Path(config_user_file)
    if not user_file_path.is_absolute():
        user_file_path = ROOT_DIR / user_file_path
    user_layer = _read_yaml_file(user_file_path, required=False)
    merged = _merge_layers(default_layer, env_layer, env_var_layer, user_layer)
    return _validate_settings(merged)


@lru_cache
def get_settings() -> Settings:
    return load_settings()


class SettingsProxy:
    def __getattr__(self, item: str) -> Any:
        return getattr(get_settings(), item)

    def model_dump(self, *args: Any, **kwargs: Any) -> dict[str, Any]:
        return get_settings().model_dump(*args, **kwargs)


settings = SettingsProxy()
