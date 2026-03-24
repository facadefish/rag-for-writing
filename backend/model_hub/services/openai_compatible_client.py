"""
文件功能概述: 统一封装OpenAI兼容上游调用能力。
输入输出约定: 输入为模型标识、任务类型与OpenAI风格请求；输出为标准JSON响应或统一错误体。
关键业务逻辑说明: 负责提供方解析、认证透传、重试机制、错误归一化与本地mock回退。
"""

from __future__ import annotations

from dataclasses import dataclass
from time import sleep, time
from typing import Any
from uuid import uuid4

import httpx

from backend.common.config import settings
from backend.model_hub.routing.repository.route_repository import route_repository


class OpenAICompatibleInvocationError(Exception):
    pass


@dataclass
class ProviderTarget:
    provider: str
    model: str
    base_url: str
    api_key: str


class OpenAICompatibleClient:
    _supported_providers = {"openai", "deepseek", "glm", "kimi", "claude"}

    def resolve_target(self, model: str | None = None, task_type: str | None = None) -> ProviderTarget:
        default_route = route_repository.resolve(task_type or "default")
        provider = default_route.provider
        selected_model = model.strip() if model else default_route.model
        parsed_provider, parsed_model = self._parse_model_prefix(selected_model)
        if parsed_provider is not None and parsed_model is not None:
            provider = parsed_provider
            selected_model = parsed_model
        base_url, api_key = self._provider_config(provider)
        return ProviderTarget(
            provider=provider,
            model=selected_model,
            base_url=base_url.rstrip("/"),
            api_key=api_key.strip(),
        )

    def generate_text(self, provider: str, model: str, prompt: str) -> str:
        target = self.resolve_target(model=f"{provider}/{model}")
        if not target.api_key:
            return f"[mock:{target.provider}:{target.model}] {prompt[:800]}"
        payload = {
            "model": target.model,
            "messages": [{"role": "user", "content": prompt}],
            "stream": False,
        }
        retries = settings.model_max_retries
        timeout = settings.model_request_timeout_seconds
        backoff = settings.model_retry_backoff_seconds
        last_error: Exception | None = None
        for attempt in range(retries + 1):
            try:
                with httpx.Client(timeout=timeout) as client:
                    response = client.post(
                        f"{target.base_url}/chat/completions",
                        headers={"Authorization": f"Bearer {target.api_key}", "Content-Type": "application/json"},
                        json=payload,
                    )
                response.raise_for_status()
                body = response.json()
                content = (
                    body.get("choices", [{}])[0]
                    .get("message", {})
                    .get("content", "")
                )
                if not isinstance(content, str) or not content.strip():
                    raise OpenAICompatibleInvocationError("模型返回内容为空")
                return content
            except (httpx.HTTPError, KeyError, TypeError, ValueError, OpenAICompatibleInvocationError) as error:
                last_error = error
                if attempt >= retries:
                    break
                sleep(backoff * (attempt + 1))
        raise OpenAICompatibleInvocationError(f"模型调用失败: {last_error}")

    async def request_json(
        self,
        method: str,
        path: str,
        payload: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        task_type: str | None = None,
        model: str | None = None,
    ) -> tuple[int, dict[str, Any]]:
        target = self.resolve_target(model=model, task_type=task_type)
        if not target.api_key and settings.app_env != "production":
            return 200, self._mock_json(path, payload, target)
        if not target.api_key:
            return 401, self.error_payload("缺少上游模型服务API Key", "authentication_error", "missing_api_key")
        timeout = settings.model_request_timeout_seconds
        async with httpx.AsyncClient(timeout=timeout) as client:
            response = await client.request(
                method=method,
                url=f"{target.base_url}{path}",
                headers={"Authorization": f"Bearer {target.api_key}", "Content-Type": "application/json"},
                json=payload,
                params=params,
            )
        data = self._safe_json(response)
        if response.status_code >= 400:
            return response.status_code, self._normalize_error(data, response.status_code)
        return response.status_code, data

    def error_payload(self, message: str, error_type: str, code: str | None = None, param: str | None = None) -> dict[str, Any]:
        return {
            "error": {
                "message": message,
                "type": error_type,
                "param": param,
                "code": code,
            }
        }

    def _parse_model_prefix(self, model: str) -> tuple[str | None, str | None]:
        if ":" in model:
            provider, actual_model = model.split(":", 1)
            provider = provider.strip().lower()
            actual_model = actual_model.strip()
            if provider in self._supported_providers and actual_model:
                return provider, actual_model
            raise OpenAICompatibleInvocationError(f"不支持的提供方前缀: {provider}")
        if "/" in model:
            provider, actual_model = model.split("/", 1)
            provider = provider.strip().lower()
            actual_model = actual_model.strip()
            if provider in self._supported_providers and actual_model:
                return provider, actual_model
            raise OpenAICompatibleInvocationError(f"不支持的提供方前缀: {provider}")
        return None, None

    def _provider_config(self, provider: str) -> tuple[str, str]:
        normalized = provider.strip().lower()
        if normalized not in self._supported_providers:
            supported = ", ".join(sorted(self._supported_providers))
            raise OpenAICompatibleInvocationError(f"不支持的提供方: {normalized}，可选: {supported}")
        base_urls = {
            "openai": str(settings.openai_base_url),
            "deepseek": str(settings.deepseek_base_url),
            "glm": str(settings.glm_base_url),
            "kimi": str(settings.kimi_base_url),
            "claude": str(settings.claude_base_url),
        }
        api_keys = {
            "openai": settings.openai_api_key,
            "deepseek": settings.deepseek_api_key,
            "glm": settings.glm_api_key,
            "kimi": settings.kimi_api_key,
            "claude": settings.claude_api_key,
        }
        return base_urls[normalized], api_keys[normalized]

    def _safe_json(self, response: httpx.Response) -> dict[str, Any]:
        try:
            payload = response.json()
        except ValueError:
            return self.error_payload("上游服务返回了非JSON响应", "api_error", "invalid_json")
        if not isinstance(payload, dict):
            return self.error_payload("上游服务响应格式无效", "api_error", "invalid_payload")
        return payload

    def _normalize_error(self, payload: dict[str, Any], status_code: int) -> dict[str, Any]:
        if "error" in payload and isinstance(payload["error"], dict):
            return payload
        return self.error_payload(
            message=payload.get("message", f"上游服务错误，HTTP {status_code}"),
            error_type="api_error",
            code=str(status_code),
        )

    def _mock_json(self, path: str, payload: dict[str, Any] | None, target: ProviderTarget) -> dict[str, Any]:
        now = int(time())
        request_payload = payload or {}
        if path == "/chat/completions":
            content = "[mock] openai-compatible response"
            return {
                "id": f"chatcmpl_{uuid4().hex}",
                "object": "chat.completion",
                "created": now,
                "model": target.model,
                "choices": [{"index": 0, "message": {"role": "assistant", "content": content}, "finish_reason": "stop"}],
                "usage": {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0},
            }
        if path == "/responses":
            return {
                "id": f"resp_{uuid4().hex}",
                "object": "response",
                "created_at": now,
                "status": "completed",
                "model": target.model,
                "output": [{"type": "message", "role": "assistant", "content": [{"type": "output_text", "text": "[mock] response output"}]}],
                "input": request_payload.get("input"),
            }
        if path.startswith("/responses/") and path.endswith("/input_items"):
            return {"object": "list", "data": [], "first_id": None, "last_id": None, "has_more": False}
        if path.startswith("/responses/") and path.endswith("/cancel"):
            response_id = path.split("/")[2]
            return {"id": response_id, "object": "response", "status": "cancelled"}
        if path.startswith("/responses/"):
            response_id = path.split("/")[2]
            return {
                "id": response_id,
                "object": "response",
                "created_at": now,
                "status": "completed",
                "model": target.model,
                "output": [{"type": "message", "role": "assistant", "content": [{"type": "output_text", "text": "[mock] response output"}]}],
            }
        if path == "/models":
            return {
                "object": "list",
                "data": [{"id": target.model, "object": "model", "owned_by": target.provider}],
            }
        if path.startswith("/models/"):
            model_id = path.split("/")[2]
            return {"id": model_id, "object": "model", "owned_by": target.provider}
        return {"object": "ok"}


openai_compatible_client = OpenAICompatibleClient()
