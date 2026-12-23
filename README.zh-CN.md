<h1 align="center">RagForWriting</h1>

<p align="center"><strong>一个以知识检索与模型路由为底座、由 Agent 驱动的写作与审阅平台。</strong><br/>
用自己的知识库写作，用规则 + 模型审阅，换模型供应商时不用改业务代码。</p>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="docs/quick-start.zh-CN.md">快速启动清单</a> ·
  <a href="docs/architecture.zh-CN.md">架构说明</a> ·
  <a href="#faq">常见问题</a>
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-2f6f4e?style=flat-square"></a>
  <a href="#quickstart"><img alt="Python" src="https://img.shields.io/badge/%E5%90%8E%E7%AB%AF-Python%20%C2%B7%20FastAPI-3776ab?style=flat-square"></a>
  <a href="#quickstart"><img alt="Frontend" src="https://img.shields.io/badge/%E5%89%8D%E7%AB%AF-React%20%2B%20Vite-61dafb?style=flat-square"></a>
  <a href="#quickstart"><img alt="Docker" src="https://img.shields.io/badge/%E5%90%AF%E5%8A%A8-Docker%20Compose-2496ed?style=flat-square"></a>
  <a href="#api"><img alt="OpenAI compatible" src="https://img.shields.io/badge/API-OpenAI%20%E5%85%BC%E5%AE%B9-10a37f?style=flat-square"></a>
  <a href="https://github.com/facadefish/rag-for-writing/releases/tag/v1.0.0"><img alt="Version" src="https://img.shields.io/badge/version-1.0.0-2f6f4e?style=flat-square"></a>
</p>

![架构图](docs/images/architecture.svg)

<a id="toc"></a>
## 目录

| 先了解 | 跑起来 | 深入看 |
|---|---|---|
| [为什么是它](#why) | [快速开始](#quickstart) | [模型路由](#models) |
| [核心能力](#features) | [系统架构](#architecture) | [API 一览](#api) |
| [常见问题](#faq) | [目录结构](#structure) | [文档索引](#docs) |

<a id="why"></a>
## 为什么是它

只会生成文字的写作工具，装起来容易，用起来难放心：它不知道你的资料，说不清一段话为什么过审，还把你锁在一家模型厂商上。

RagForWriting 反着来：

- **知识先行**——先入库、切分、版本化，再检索证据，最后才写
- **审阅在环**——规则检查 + 模型辅助审阅，结果与稿件放在一起
- **模型可换**——改写、大纲、审阅、续写等每个任务都映射到一对供应商/模型配置
- **单一网关**——前端只面对一个 API 入口，服务边界清晰、可替换
- **不藏私**——对外是 OpenAI 兼容端点，现有 SDK 与工具直接可用

<a id="features"></a>
## 核心能力

- **FastAPI 微服务后端**——网关、用户、知识、写作、审阅、协作与模型中枢
- **React + Vite 前端**——写作、审阅、知识库管理在同一工作台内完成
- **知识库流水线**——导入、切分、检索、版本管理，向量存于 Qdrant
- **模型中枢**——在 OpenAI 兼容供应商之上做路由、缓存与调用计量
- **可协作的服务层**——网关背后的实时通道支持
- **一键启动**——`npm run dev` 自动准备 env、装前端依赖、拉起 Docker 服务并检查网关健康

<a id="architecture"></a>
## 系统架构

前端请求网关，网关路由到业务服务；服务在需要上下文或生成时调用知识服务与模型中枢，并通过 PostgreSQL、Redis、Qdrant 持久化。

![架构图](docs/images/architecture.svg)

详细文字说明见 [docs/architecture.zh-CN.md](docs/architecture.zh-CN.md)（英文：[docs/architecture.en.md](docs/architecture.en.md)）。

<a id="quickstart"></a>
## 快速开始

环境要求：**Node.js**、**Docker**；若后端不走 Docker，另需 Python 3.10+。

```bash
git clone https://github.com/facadefish/rag-for-writing.git
cd rag-for-writing
npm run dev          # yarn dev / pnpm dev 亦可
```

脚本会做这些事：

1. 缺 `.env` 时从 `.env.example` 生成，缺 `config/user.override.yaml` 时从示例生成
2. 首次运行时生成本地密钥
3. 自动安装缺失的前端依赖
4. 启动 Docker Compose 服务与后端
5. 轮询网关健康检查 `http://localhost:8000/health`

打开 **http://localhost:5173** 即可使用。

常用变体：

```bash
npm run dev:check     # 只做启动前检查
npm run dev:prepare   # 只准备 env 文件，不启动
```

完整清单与排错见 [docs/quick-start.zh-CN.md](docs/quick-start.zh-CN.md)。

<a id="models"></a>
## 模型路由

复制覆盖模板并填入密钥：

```bash
cp config/user.override.example.yaml config/user.override.yaml
```

然后在 `.env` 中配置供应商密钥：

```
OPENAI_API_KEY=...
DEEPSEEK_API_KEY=...
GLM_API_KEY=...
KIMI_API_KEY=...
CLAUDE_API_KEY=...
```

在 `config/user.override.yaml` 中为每个任务指定供应商与模型：

```
MODEL_PROVIDER_DEFAULT / MODEL_NAME_DEFAULT
MODEL_PROVIDER_CONTINUATION / MODEL_NAME_CONTINUATION
MODEL_PROVIDER_REWRITE / MODEL_NAME_REWRITE
MODEL_PROVIDER_OUTLINE / MODEL_NAME_OUTLINE
MODEL_PROVIDER_REVIEW / MODEL_NAME_REVIEW
```

改完重启服务即可。缺少某个 Key 只会让对应供应商不可用，本地与其他 OpenAI 兼容端点不受影响。

<a id="api"></a>
## API 一览

模型中枢在 `/v1` 下提供 OpenAI 兼容端点：

| 方法 | 路径 |
|---|---|
| POST | `/v1/chat/completions` |
| POST | `/v1/responses` |
| GET | `/v1/responses/{response_id}` |
| POST | `/v1/responses/{response_id}/cancel` |
| DELETE | `/v1/responses/{response_id}` |
| GET | `/v1/responses/{response_id}/input_items` |
| GET | `/v1/models` |
| GET | `/v1/models/{model_id}` |

统一上游调用客户端见 [`backend/model_hub/services/openai_compatible_client.py`](backend/model_hub/services/openai_compatible_client.py)；兼容性规范见 [docs/api/openai-compatibility-spec.zh-CN.md](docs/api/openai-compatibility-spec.zh-CN.md)。

<a id="structure"></a>
## 目录结构

```
backend/                FastAPI 服务
  gateway/              统一入口与路由
  user_service/         认证、用户、权限
  knowledge_service/    导入、切分、检索、版本管理
  writing_service/      写作辅助与风格流程
  review_service/       规则 + 模型审阅
  collab_service/       实时协作
  model_hub/            路由、缓存、计量、OpenAI 兼容客户端
frontend/               React + TypeScript + Vite
config/                 user.override.yaml 与示例
docs/                   架构、API 规范、快速开始、交付说明
scripts/dev.mjs         一键启动脚本
docker-compose.yml      PostgreSQL、Redis、Qdrant、gateway、frontend
```

<a id="docs"></a>
## 文档索引

- [架构说明（中文）](docs/architecture.zh-CN.md) · [Architecture (EN)](docs/architecture.en.md)
- [快速启动清单](docs/quick-start.zh-CN.md)
- [OpenAI 兼容规范](docs/api/openai-compatibility-spec.zh-CN.md)
- [模型路由 API](docs/api/model-routing-api.md)
- [模型适配指南](docs/model-adapter-guide.md)
- [配置参考](docs/configuration.md)
- [Docker Compose 部署](docs/deployment/docker-compose.md)
- [用户手册](docs/user/user-manual.md)
- [变更记录](CHANGELOG.md)

<a id="faq"></a>
## 常见问题

**Q：没有 API Key 能启动吗？**
能。整套服务可先起来；生成与审阅功能需要至少配置一个供应商。

**Q：支持哪些模型？**
任何 OpenAI 兼容端点。示例里已接好 OpenAI、DeepSeek、GLM、Kimi、Claude。

**Q：必须用 Docker 吗？**
内置的 PostgreSQL、Redis、Qdrant 需要 Docker；也可以把连接指向外部实例。

**Q：数据存在哪？**
PostgreSQL、Redis、Qdrant 都由本地 Docker Compose 承载；模型调用只发往你配置的供应商。

**Q：API 稳定吗？**
`/v1` 端点遵循 OpenAI 形态，并有兼容性规范约束；测试目录见 [`tests/`](tests)；变更见 [CHANGELOG.md](CHANGELOG.md)。

<a id="license"></a>
## License

[MIT](LICENSE)——另见 [CONTRIBUTING.md](CONTRIBUTING.md)、[SECURITY.md](SECURITY.md) 与 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。
