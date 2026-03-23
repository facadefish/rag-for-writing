from __future__ import annotations

from dataclasses import dataclass, field
from time import sleep
from typing import Any

import httpx

from backend.common.config import settings


class ModelInvocationError(Exception):
    pass


@dataclass
class AdapterRequest:
    provider: str
    model: str
    prompt: str
    task_type: str
    messages: list[dict[str, str]] = field(default_factory=list)


class BaseModelAdapter:
    provider_name: str = ""

    @property
    def base_url(self) -> str:
        raise NotImplementedError

    @property
    def api_key(self) -> str:
        raise NotImplementedError

    @property
    def endpoint_path(self) -> str:
        raise NotImplementedError

    def build_headers(self) -> dict[str, str]:
        raise NotImplementedError

    def build_payload(self, request: AdapterRequest) -> dict[str, Any]:
        raise NotImplementedError

    def parse_response(self, payload: dict[str, Any]) -> str:
        raise NotImplementedError

    def mock_response(self, request: AdapterRequest) -> str:
        return f"[mock:{request.provider}:{request.model}] {request.prompt[:800]}"

    def _build_url(self) -> str:
        base_url = self.base_url.rstrip("/")
        endpoint_path = self.endpoint_path.strip("/")
        return f"{base_url}/{endpoint_path}"

    def generate(self, request: AdapterRequest) -> str:
        if not self.api_key:
            return self.mock_response(request)
        retries = settings.model_max_retries
        timeout = settings.model_request_timeout_seconds
        backoff = settings.model_retry_backoff_seconds
        last_error: Exception | None = None
        for attempt in range(retries + 1):
            try:
                with httpx.Client(timeout=timeout) as client:
                    response = client.post(
                        self._build_url(),
                        headers=self.build_headers(),
                        json=self.build_payload(request),
                    )
                response.raise_for_status()
                content = self.parse_response(response.json())
                if not content.strip():
                    raise ModelInvocationError(f"{self.provider_name} 返回空内容")
                return content
            except (httpx.HTTPError, KeyError, ValueError, TypeError, ModelInvocationError) as error:
                last_error = error
                if attempt >= retries:
                    break
                sleep(backoff * (attempt + 1))
        raise ModelInvocationError(f"{self.provider_name} 调用失败: {last_error}")
