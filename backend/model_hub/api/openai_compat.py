"""
文件功能概述: 对外暴露OpenAI兼容 `/v1` 协议端点。
输入输出约定: 输入为Bearer认证与OpenAI风格JSON/SSE请求；输出为OpenAI风格响应与错误对象。
关键业务逻辑说明: 统一认证校验、请求转发、错误归一化与流式代理。
"""

from __future__ import annotations

import json
from typing import Any

import httpx
from fastapi import APIRouter, Header, Query, Request
from fastapi.responses import JSONResponse, StreamingResponse

from backend.common.config import settings
from backend.model_hub.services.openai_compatible_client import openai_compatible_client

router = APIRouter(prefix="/v1", tags=["openai-compatible"])


def _auth_error() -> JSONResponse:
    return JSONResponse(
        status_code=401,
        content=openai_compatible_client.error_payload(
            message="Missing or invalid Authorization header",
            error_type="authentication_error",
            code="invalid_api_key",
        ),
    )


def _authorized(authorization: str | None) -> bool:
    if not authorization:
        return False
    if not authorization.startswith("Bearer "):
        return False
    token = authorization.removeprefix("Bearer ").strip()
    return bool(token)


def _normalize_payload_model(payload: dict[str, Any], model: str) -> dict[str, Any]:
    next_payload = dict(payload)
    next_payload["model"] = model
    return next_payload


@router.post("/chat/completions")
async def chat_completions(
    request: Request,
    authorization: str | None = Header(default=None),
    task_type: str | None = Query(default=None),
):
    if not _authorized(authorization):
        return _auth_error()
    payload = await request.json()
    if not isinstance(payload, dict):
        return JSONResponse(
            status_code=400,
            content=openai_compatible_client.error_payload(
                message="Request body must be a JSON object",
                error_type="invalid_request_error",
                code="invalid_body",
            ),
        )
    target = openai_compatible_client.resolve_target(
        model=payload.get("model"),
        task_type=task_type,
    )
    forward_payload = _normalize_payload_model(payload, target.model)
    if payload.get("stream") is True:
        if not target.api_key and settings.app_env != "production":
            async def mock_stream():
                chunk = {
                    "id": f"chatcmpl_mock_{target.model}",
                    "object": "chat.completion.chunk",
                    "choices": [{"index": 0, "delta": {"content": "[mock] stream output"}, "finish_reason": "stop"}],
                    "model": target.model,
                }
                yield f"data: {json.dumps(chunk, ensure_ascii=False)}\n\n".encode("utf-8")
                yield b"data: [DONE]\n\n"

            return StreamingResponse(mock_stream(), media_type="text/event-stream")

        if not target.api_key:
            return JSONResponse(
                status_code=401,
                content=openai_compatible_client.error_payload(
                    message="Missing upstream API key",
                    error_type="authentication_error",
                    code="missing_api_key",
                ),
            )

        async def stream_proxy():
            timeout = settings.model_request_timeout_seconds
            async with httpx.AsyncClient(timeout=timeout) as client:
                async with client.stream(
                    method="POST",
                    url=f"{target.base_url}/chat/completions",
                    headers={"Authorization": f"Bearer {target.api_key}", "Content-Type": "application/json"},
                    json=forward_payload,
                ) as response:
                    if response.status_code >= 400:
                        body = openai_compatible_client.error_payload(
                            message=f"upstream returned {response.status_code}",
                            error_type="api_error",
                            code=str(response.status_code),
                        )
                        try:
                            data = response.json()
                            if isinstance(data, dict):
                                body = data if "error" in data else body
                        except ValueError:
                            pass
                        yield f"data: {json.dumps(body, ensure_ascii=False)}\n\n".encode("utf-8")
                        yield b"data: [DONE]\n\n"
                        return
                    async for chunk in response.aiter_bytes():
                        if chunk:
                            yield chunk

        return StreamingResponse(stream_proxy(), media_type="text/event-stream")

    status_code, data = await openai_compatible_client.request_json(
        method="POST",
        path="/chat/completions",
        payload=forward_payload,
        task_type=task_type,
        model=payload.get("model"),
    )
    return JSONResponse(status_code=status_code, content=data)


@router.post("/responses")
async def create_response(
    request: Request,
    authorization: str | None = Header(default=None),
    task_type: str | None = Query(default=None),
):
    if not _authorized(authorization):
        return _auth_error()
    payload = await request.json()
    if not isinstance(payload, dict):
        payload = {}
    status_code, data = await openai_compatible_client.request_json(
        method="POST",
        path="/responses",
        payload=payload,
        task_type=task_type,
        model=payload.get("model"),
    )
    return JSONResponse(status_code=status_code, content=data)


@router.get("/responses/{response_id}")
async def get_response(
    response_id: str,
    authorization: str | None = Header(default=None),
    task_type: str | None = Query(default=None),
    model: str | None = Query(default=None),
):
    if not _authorized(authorization):
        return _auth_error()
    status_code, data = await openai_compatible_client.request_json(
        method="GET",
        path=f"/responses/{response_id}",
        task_type=task_type,
        model=model,
    )
    return JSONResponse(status_code=status_code, content=data)


@router.post("/responses/{response_id}/cancel")
async def cancel_response(
    response_id: str,
    authorization: str | None = Header(default=None),
    task_type: str | None = Query(default=None),
    model: str | None = Query(default=None),
):
    if not _authorized(authorization):
        return _auth_error()
    status_code, data = await openai_compatible_client.request_json(
        method="POST",
        path=f"/responses/{response_id}/cancel",
        task_type=task_type,
        model=model,
    )
    return JSONResponse(status_code=status_code, content=data)


@router.delete("/responses/{response_id}")
async def delete_response(
    response_id: str,
    authorization: str | None = Header(default=None),
    task_type: str | None = Query(default=None),
    model: str | None = Query(default=None),
):
    if not _authorized(authorization):
        return _auth_error()
    status_code, data = await openai_compatible_client.request_json(
        method="DELETE",
        path=f"/responses/{response_id}",
        task_type=task_type,
        model=model,
    )
    return JSONResponse(status_code=status_code, content=data)


@router.get("/responses/{response_id}/input_items")
async def list_response_input_items(
    response_id: str,
    authorization: str | None = Header(default=None),
    task_type: str | None = Query(default=None),
    model: str | None = Query(default=None),
):
    if not _authorized(authorization):
        return _auth_error()
    status_code, data = await openai_compatible_client.request_json(
        method="GET",
        path=f"/responses/{response_id}/input_items",
        task_type=task_type,
        model=model,
    )
    return JSONResponse(status_code=status_code, content=data)


@router.get("/models")
async def list_models(
    authorization: str | None = Header(default=None),
    task_type: str | None = Query(default=None),
    model: str | None = Query(default=None),
):
    if not _authorized(authorization):
        return _auth_error()
    status_code, data = await openai_compatible_client.request_json(
        method="GET",
        path="/models",
        task_type=task_type,
        model=model,
    )
    return JSONResponse(status_code=status_code, content=data)


@router.get("/models/{model_id}")
async def get_model(
    model_id: str,
    authorization: str | None = Header(default=None),
    task_type: str | None = Query(default=None),
):
    if not _authorized(authorization):
        return _auth_error()
    status_code, data = await openai_compatible_client.request_json(
        method="GET",
        path=f"/models/{model_id}",
        task_type=task_type,
        model=model_id,
    )
    return JSONResponse(status_code=status_code, content=data)
