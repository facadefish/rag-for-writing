/**
 * 文件功能概述: 智能写作页面。
 *  * 输入输出约定: 输入为写作会话上下文；输出为写作功能说明与协作状态展示。
 * 关键业务逻辑说明: 集成实时协作状态组件，验证写作场景WebSocket连通性。
 */

import { RealtimeStatus } from "../components/RealtimeStatus";

export function WritingPage() {
  return (
    <section>
      <h2>智能写作</h2>
      <p>续写、改写、大纲、引用建议与一致性评分。</p>
      <RealtimeStatus docId="writing-demo" />
    </section>
  );
}
