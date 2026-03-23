from __future__ import annotations

from typing import Any

from backend.common.config import settings
from backend.model_hub.services.providers.base import AdapterRequest, BaseModelAdapter, ModelInvocationError


class DeepSeekAdapter(BaseModelAdapter):
    provider_name = "deepseek"

    @property
    def base_url(self) -> str:
        return str(settings.deepseek_base_url)

    @property
    def api_key(self) -> str:
        return settings.deepseek_api_key

    @property
    def endpoint_path(self) -> str:
        return "chat/completions"

    def build_headers(self) -> dict[str, str]:
        return {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}

    def build_payload(self, request: AdapterRequest) -> dict[str, Any]:
        messages = request.messages or [{"role": "user", "content": request.prompt}]
        return {
            "model": request.model,
            "messages": messages,
            "temperature": 0.2,
        }

    def parse_response(self, payload: dict[str, Any]) -> str:
        choices = payload.get("choices")
        if not choices:
            raise ModelInvocationError("DeepSeek响应缺少choices")
        return str(choices[0].get("message", {}).get("content", ""))
