# RagForWriting

RagForWriting 是一个面向写作与审阅场景的 Agent 化平台，结合知识检索与模型路由能力，支持从内容生成到质量审阅的完整流程。

[English README](./README.md)

## 核心能力
- 基于 FastAPI 的微服务后端架构
- React + Vite 前端，覆盖写作、审阅、知识库管理流程
- 知识入库、切分、检索、版本管理
- 模型中枢提供路由、缓存、调用计量能力
- 网关与协作服务支持统一接入与实时扩展

## 技术栈
- 后端：Python、FastAPI、Pydantic
- 前端：React、TypeScript、Vite
- 基础设施：Docker Compose、PostgreSQL、Redis、Qdrant

## 快速开始
1. 执行一键启动（任选其一）：
   - `npm run dev`
   - `yarn dev`
   - `pnpm dev`
2. 打开演示页面：
   - `http://localhost:5173`
3. 验证网关状态：
   - `http://localhost:8000/health`

说明：
- 首次执行会自动生成 `.env` 和 `config/user.override.yaml`（若缺失）
- 会自动安装前端缺失依赖并拉起最小后端服务
- 详细清单与排障见 `docs/quick-start.zh-CN.md`

## OpenAI 兼容模型接入
- 上游统一调用入口：
  - `backend/model_hub/services/openai_compatible_client.py`
- model-hub 对外 OpenAI 兼容端点：
  - `POST /v1/chat/completions`
  - `POST /v1/responses`
  - `GET /v1/responses/{response_id}`
  - `POST /v1/responses/{response_id}/cancel`
  - `DELETE /v1/responses/{response_id}`
  - `GET /v1/responses/{response_id}/input_items`
  - `GET /v1/models`
  - `GET /v1/models/{model_id}`
- 规范文档：
  - `docs/api/openai-compatibility-spec.zh-CN.md`

## 模型切换步骤
1. 复制用户覆盖模板：
   - `cp config/user.override.example.yaml config/user.override.yaml`
2. 在 `.env` 填写所需厂商密钥：
   - `OPENAI_API_KEY`、`DEEPSEEK_API_KEY`、`GLM_API_KEY`、`KIMI_API_KEY`、`CLAUDE_API_KEY`
3. 修改路由映射：
   - `MODEL_PROVIDER_DEFAULT`、`MODEL_NAME_DEFAULT`
   - `MODEL_PROVIDER_CONTINUATION`、`MODEL_NAME_CONTINUATION`
   - `MODEL_PROVIDER_REWRITE`、`MODEL_NAME_REWRITE`
   - `MODEL_PROVIDER_OUTLINE`、`MODEL_NAME_OUTLINE`
   - `MODEL_PROVIDER_REVIEW`、`MODEL_NAME_REVIEW`
4. 重启服务：
   - `docker compose up --build -d`

## 已验证模型清单
| 厂商 | 已验证模型 | API 版本/端点 | 所需权限 | 费用说明 |
| --- | --- | --- | --- | --- |
| OpenAI | gpt-4o-mini | `/v1/chat/completions` | 开通对应模型的 API Key | 按 Token 计费 |
| DeepSeek | deepseek-chat | `/v1/chat/completions` | 开通 DeepSeek 模型访问权限 | 按输入/输出 Token 计费 |
| GLM | glm-4-flash | `/api/paas/v4/chat/completions` | 智谱控制台 API Key 权限 | 按模型档位 Token 计费 |
| Kimi | moonshot-v1-8k | `/v1/chat/completions` | Moonshot 账号与 API 配额 | 按上下文窗口 Token 计费 |
| Claude | claude-3-5-sonnet-20241022 | `/v1/messages` | Anthropic API Key 与模型权限 | 按输入/输出 Token 计费 |

## 权限与费用说明
- 厂商价格会随时间、地区和账号等级变化。
- 上线前请在各厂商控制台核对最新计费标准。
- 未配置密钥时自动进入 mock 模式，便于本地零配置体验。

## Docker Compose 零配置体验
- `docker-compose.yml` 已内置可选模型环境变量和默认值。
- 可选覆盖示例：`docker-compose.models.example.yml`。
- 不填密钥可直接运行 mock 模式：
  - `docker compose up --build`
- 切换厂商无需改代码，只需修改 `.env` 与 `config/user.override.yaml`。

## 仓库结构
- `backend/`：后端微服务与公共模块
- `frontend/`：前端应用
- `docs/`：架构、部署、用户文档
- `tests/`：单元、集成、压测、A/B 测试资产
- `examples/`：示例代码与演示脚本

## 文档索引
- 5 分钟快速开始：`docs/quick-start.zh-CN.md`
- 项目结构说明：`docs/delivery/project-structure.md`
- 架构说明（中文）：`docs/architecture.zh-CN.md`
- Architecture (English): `docs/architecture.en.md`
- 路由架构对比与迁移方案：`docs/architecture/model-routing-comparison-and-migration.md`
- 模型接入指南：`docs/model-adapter-guide.md`
- 模型路由 API 文档：`docs/api/model-routing-api.md`
- OpenAI 兼容接入规范：`docs/api/openai-compatibility-spec.zh-CN.md`
- v1.0.0 发布说明：`docs/release/release-note-v1.0.0.zh-CN.md`
- 贡献指南：`CONTRIBUTING.md`
- 社区行为准则：`CODE_OF_CONDUCT.md`
- 安全策略：`SECURITY.md`
- 治理规则：`GOVERNANCE.md`
- 开源发布计划：`docs/release/open-source-readiness-plan.md`

## 开发与验证
- 后端测试：`python -m pytest -q`
- 前端构建：`cd frontend && npm run build`
- 路由层覆盖率门禁：
  - `python -m pytest tests/unit tests/integration --cov=backend.model_hub.routing --cov-report=term --cov-fail-under=80`
- OpenAI兼容专项测试：
  - `python -m pytest tests/unit/test_openai_compatible_client.py -q`
  - `python -m pytest tests/integration/test_openai_compat_endpoints.py -q`
  - `python -m pytest tests/integration/test_model_generate_endpoint.py -q`
- k6 压测：
  - `k6 run tests/load/k6/model-routing-benchmark.js --summary-export=tests/load/k6/model-routing-summary.json`

## 开源许可证
本项目采用 MIT License，详见 `LICENSE`。
