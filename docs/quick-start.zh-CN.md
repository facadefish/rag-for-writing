# 快速开始（5 分钟可运行）

## 目标

- 新用户仅做最小配置即可启动演示环境
- 首次启动后可访问前端演示页面与网关健康接口

## 一键启动

1. 进入项目根目录。
2. 执行以下任意命令：
   - `npm run dev`
   - `yarn dev`
   - `pnpm dev`
3. 等待脚本自动完成：
   - 生成 `.env`（若不存在）并自动填充基础密钥占位值
   - 生成 `config/user.override.yaml`（若不存在）
   - 自动安装前端缺失依赖
   - 自动拉起基础后端服务（默认 minimal）
   - 自动启动前端开发服务器

启动完成后：
- 前端演示页：`http://localhost:5173`
- 网关健康检查：`http://localhost:8000/health`

## 环境要求检查清单

- [ ] Node.js 18+（建议 LTS）
- [ ] npm / yarn / pnpm 任意一种
- [ ] Docker Desktop 4.0+（含 Docker Compose）
- [ ] 本机可用端口：`5173`、`8000`、`5432`、`6379`、`6333`
- [ ] 首次启动可访问外网镜像源（用于拉取容器镜像与安装依赖）

可先执行：
- `npm run dev:check`

## 最小化配置选项

默认无需改动任何配置即可进入本地演示模式（Mock 可用）。

可按需切换后端启动范围：
- `RFW_BACKEND_MODE=minimal npm run dev`：仅基础依赖 + 网关（默认）
- `RFW_BACKEND_MODE=full npm run dev`：拉起全部后端服务
- `RFW_BACKEND_MODE=none npm run dev`：仅启动前端

可按需指定前端包管理器：
- `RFW_PACKAGE_MANAGER=npm npm run dev`
- `RFW_PACKAGE_MANAGER=yarn npm run dev`
- `RFW_PACKAGE_MANAGER=pnpm npm run dev`

## 常见错误排查

1. `未检测到 Docker` 或 `docker compose` 报错
   - 确认 Docker Desktop 已启动
   - 执行 `docker compose version` 验证可用性

2. `未检测到 yarn/pnpm`
   - 改用已安装的包管理器：`npm run dev`
   - 或安装对应工具后重试

3. `网关在120秒内未通过健康检查`
   - 执行 `docker compose ps` 查看容器状态
   - 执行 `docker compose logs gateway` 查看网关日志
   - 检查 `8000/5432/6379/6333` 端口是否被占用

4. 前端启动失败或页面白屏
   - 删除 `frontend/node_modules` 后重试启动
   - 执行 `cd frontend && npm run build` 检查构建错误

5. 首次启动较慢
   - 属于正常现象（镜像拉取与依赖安装）
   - 二次启动通常明显加快
