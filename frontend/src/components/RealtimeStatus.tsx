/**
 * 文件功能概述: 展示文档协作WebSocket连接状态。
 *  * 输入输出约定: 输入为文档ID；输出为连接状态文本。
 * 关键业务逻辑说明: 组件生命周期内维护WebSocket连接并在断开时自动清理。
 */

import { useEffect, useState } from "react";

type Props = {
  docId: string;
};

export function RealtimeStatus({ docId }: Props) {
  const [status, setStatus] = useState("disconnected");

  useEffect(() => {
    const ws = new WebSocket(`ws://localhost:8016/ws/${docId}`);
    ws.onopen = () => setStatus("connected");
    ws.onclose = () => setStatus("disconnected");
    return () => ws.close();
  }, [docId]);

  return <span>协作状态: {status}</span>;
}
