"""
文件功能概述: 协作服务入口，提供实时WebSocket文档通道。
输入输出约定: 输入为WebSocket消息与文档ID；输出为同房间广播消息与健康状态。
关键业务逻辑说明: 为文档协作提供基础消息分发能力，支撑实时状态与版本通知。
"""

from fastapi import FastAPI, WebSocket, WebSocketDisconnect

from backend.common.schemas.base import HealthResponse
from backend.collab_service.ws import manager

app = FastAPI(title="collab-service", version="0.1.0")


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(service="collab-service", status="ok")


@app.websocket("/ws/{doc_id}")
async def doc_channel(websocket: WebSocket, doc_id: str) -> None:
    await manager.connect(doc_id, websocket)
    try:
        while True:
            message = await websocket.receive_text()
            await manager.broadcast(doc_id, message)
    except WebSocketDisconnect:
        manager.disconnect(doc_id, websocket)
