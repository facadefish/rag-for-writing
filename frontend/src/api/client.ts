/**
 * 文件功能概述: 前端网关API调用封装。
 *  * 输入输出约定: 输入为无参调用；输出为网关服务路由映射JSON。
 * 关键业务逻辑说明: 封装统一错误处理，简化页面层对网关探活与路由展示调用。
 */

const API_BASE = "http://localhost:8000";

export async function getRoutes() {
  const response = await fetch(`${API_BASE}/routes`);
  if (!response.ok) {
    throw new Error("Failed to fetch routes");
  }
  return response.json();
}
