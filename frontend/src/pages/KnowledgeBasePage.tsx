/**
 * 文件功能概述: 知识库管理页面。
 *  * 输入输出约定: 输入为网关路由查询结果；输出为知识库页面基础信息与服务映射展示。
 * 关键业务逻辑说明: 页面初始化时读取网关路由信息，用于联通性自检。
 */

import { useEffect, useState } from "react";
import { getRoutes } from "../api/client";

export function KnowledgeBasePage() {
  const [routes, setRoutes] = useState<Record<string, string>>({});

  useEffect(() => {
    getRoutes().then((data) => setRoutes(data.services ?? {})).catch(() => setRoutes({}));
  }, []);

  return (
    <section>
      <h2>知识库管理</h2>
      <p>支持 PDF、DOCX、TXT、Markdown 导入与检索。</p>
      <pre>{JSON.stringify(routes, null, 2)}</pre>
    </section>
  );
}
