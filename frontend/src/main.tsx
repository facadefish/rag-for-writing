/**
 * 文件功能概述: 前端应用入口，挂载路由容器并渲染根组件。
 *  * 输入输出约定: 输入为浏览器DOM中的 #root 节点；输出为已挂载的React应用。
 * 关键业务逻辑说明: 统一启用 BrowserRouter，确保所有页面路由在单页应用内生效。
 */

import React from "react";
import ReactDOM from "react-dom/client";
import { BrowserRouter } from "react-router-dom";
import { AppRouter } from "./app/router";

ReactDOM.createRoot(document.getElementById("root")!).render(
  <React.StrictMode>
    <BrowserRouter>
      <AppRouter />
    </BrowserRouter>
  </React.StrictMode>
);
