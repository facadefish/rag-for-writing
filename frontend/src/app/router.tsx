/**
 * 文件功能概述: 定义前端导航与页面路由布局。
 *  * 输入输出约定: 输入为浏览器路由路径；输出为对应页面组件渲染结果。
 * 关键业务逻辑说明: 统一维护知识库、写作、审阅、模型、报告页面路由入口。
 */

import { Link, Route, Routes } from "react-router-dom";
import { KnowledgeBasePage } from "../pages/KnowledgeBasePage";
import { WritingPage } from "../pages/WritingPage";
import { ReviewPage } from "../pages/ReviewPage";
import { ModelCenterPage } from "../pages/ModelCenterPage";
import { ReportPage } from "../pages/ReportPage";

export function AppRouter() {
  return (
    <div style={{ display: "grid", gridTemplateColumns: "220px 1fr", minHeight: "100vh" }}>
      <aside style={{ borderRight: "1px solid #ddd", padding: 16 }}>
        <h3>RagForWriting</h3>
        <nav style={{ display: "grid", gap: 8 }}>
          <Link to="/">知识库</Link>
          <Link to="/writing">写作</Link>
          <Link to="/review">审阅</Link>
          <Link to="/models">模型</Link>
          <Link to="/report">报告</Link>
        </nav>
      </aside>
      <main style={{ padding: 16 }}>
        <Routes>
          <Route path="/" element={<KnowledgeBasePage />} />
          <Route path="/writing" element={<WritingPage />} />
          <Route path="/review" element={<ReviewPage />} />
          <Route path="/models" element={<ModelCenterPage />} />
          <Route path="/report" element={<ReportPage />} />
        </Routes>
      </main>
    </div>
  );
}
