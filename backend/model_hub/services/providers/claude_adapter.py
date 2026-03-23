from __future__ import annotations

from typing import Any

from backend.common.config import settings
from backend.model_hub.services.providers.base import AdapterRequest, BaseModelAdapter, ModelInvocationError


class ClaudeAdapter(BaseModelAdapter):
    provider_name = "claude"

    @property
    def base_url(self) -> str:
        return str(settings.claude_base_url)

    @property
    def api_key(self) -> str:
        return settings.claude_api_key

    @property
    def endpoint_path(self) -> str:
        return "messages"

    def build_headers(self) -> dict[str, str]:
        return {
            "x-api-key": self.api_key,
            "anthropic-version": "2023-06-01",
            "Content-Type": "application/json",
        }

    def build_payload(self, request: AdapterRequest) -> dict[str, Any]:
        messages = request.messages or [{"role": "user", "content": request.prompt}]
        return {
            "model": request.model,
            "max_tokens": 2048,
            "messages": messages,
        }

    def parse_response(self, payload: dict[str, Any]) -> str:
        content_items = payload.get("content")
        if not content_items:
            raise ModelInvocationError("Claude响应缺少content")
        texts = [str(item.get("text", "")) for item in content_items if isinstance(item, dict)]
        return "".join(texts)
