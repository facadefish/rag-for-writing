# 项目结构说明（标准化）

## 顶层目录

```text
RagForWriting/
├─ backend/                         后端微服务与共享模块
├─ frontend/                        React + Vite 前端应用
├─ config/                          分层配置与覆盖模板
├─ docs/                            架构、部署、交付与使用文档
├─ tests/                           单元/集成/压测测试
├─ examples/                        示例脚本
├─ sdk/                             SDK 代码
├─ scripts/                         初始化与一键启动脚本
├─ docker-compose.yml               本地容器编排入口
├─ .env.example                     环境变量模板
├─ package.json                     工作区启动命令入口
└─ README.zh-CN.md / README.md      项目主说明
```

## 后端结构

```text
backend/
├─ common/                          配置、日志、安全、基础 schema
├─ gateway/                         API 网关与服务路由
├─ user_service/                    用户与权限
├─ knowledge_service/               知识库管理与检索
├─ writing_service/                 写作生成能力
├─ review_service/                  评审与增强能力
├─ model_hub/                       模型路由与OpenAI兼容接入
├─ collab_service/                  协作与实时连接
└─ db/                              数据库迁移与结构文档
```

## 前端结构

```text
frontend/
├─ src/
│  ├─ api/                          前端 API 客户端
│  ├─ app/                          路由与应用壳
│  ├─ components/                   通用组件
│  └─ pages/                        业务页面
├─ package.json                     前端依赖与脚本
├─ vite.config.ts                   Vite 配置
└─ tsconfig.json                    TypeScript 配置
```

## 初始化与启动关键文件

- `scripts/dev.mjs`：一键启动、依赖自检与自动安装入口
- `package.json`：支持 `npm run dev`、`yarn dev`、`pnpm dev`
- `.env.example`：最小必需配置模板
- `config/user.override.example.yaml`：用户可选覆盖模板
- `docs/quick-start.zh-CN.md`：5 分钟快速开始与排障指南

## 配置优先级

1. `config/default.yaml`
2. `config/{APP_ENV}.yaml`
3. `.env` 与系统环境变量
4. `config/user.override.yaml`
