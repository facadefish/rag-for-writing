"""
文件功能概述: WebSocket连接管理器，实现按文档房间连接与广播。
输入输出约定: 输入为房间ID、连接对象与消息文本；输出为连接状态变化与消息推送副作用。
关键业务逻辑说明: 维护房间连接池并在断连时回收连接，确保广播通道稳定。
"""

from collections import defaultdict

from fastapi import WebSocket


class ConnectionManager:
    def __init__(self) -> None:
        self._rooms: dict[str, list[WebSocket]] = defaultdict(list)

    async def connect(self, room_id: str, websocket: WebSocket) -> None:
        await websocket.accept()
        self._rooms[room_id].append(websocket)

    def disconnect(self, room_id: str, websocket: WebSocket) -> None:
        self._rooms[room_id] = [conn for conn in self._rooms[room_id] if conn is not websocket]

    async def broadcast(self, room_id: str, message: str) -> None:
        for connection in self._rooms[room_id]:
            await connection.send_text(message)


manager = ConnectionManager()
