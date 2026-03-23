/**
 * 文件功能概述: 前端Vite构建与开发服务器配置。
 *  * 输入输出约定: 输入为Vite配置项；输出为可被构建工具消费的配置对象。
 * 关键业务逻辑说明: 统一指定主机与端口，便于容器与本机两种模式一致访问。
 */

import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  server: {
    host: "0.0.0.0",
    port: 5173
  }
});
