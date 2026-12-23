<h1 align="center">RagForWriting</h1>

<p align="center"><strong>An agent-driven writing and review platform built on knowledge retrieval and model routing.</strong><br/>
Write with your own knowledge base, review with rules plus models, and switch model providers without touching business code.</p>

<p align="center">
  <a href="README.zh-CN.md">中文</a> ·
  <a href="docs/quick-start.zh-CN.md">Quick-start checklist</a> ·
  <a href="docs/architecture.en.md">Architecture</a> ·
  <a href="#faq">FAQ</a>
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-2f6f4e?style=flat-square"></a>
  <a href="#quickstart"><img alt="Python" src="https://img.shields.io/badge/backend-Python%20%C2%B7%20FastAPI-3776ab?style=flat-square"></a>
  <a href="#quickstart"><img alt="Frontend" src="https://img.shields.io/badge/frontend-React%20%2B%20Vite-61dafb?style=flat-square"></a>
  <a href="#quickstart"><img alt="Docker" src="https://img.shields.io/badge/runs%20with-Docker%20Compose-2496ed?style=flat-square"></a>
  <a href="#api"><img alt="OpenAI compatible" src="https://img.shields.io/badge/API-OpenAI--compatible-10a37f?style=flat-square"></a>
  <a href="https://github.com/facadefish/rag-for-writing/releases/tag/v1.0.0"><img alt="Version" src="https://img.shields.io/badge/version-1.0.0-2f6f4e?style=flat-square"></a>
</p>

![Architecture](docs/images/architecture.svg)

<a id="toc"></a>
## Contents

| Understand it | Run it | Go deeper |
|---|---|---|
| [Why RagForWriting](#why) | [Quick start](#quickstart) | [Model routing](#models) |
| [Core capabilities](#features) | [Architecture](#architecture) | [API surface](#api) |
| [FAQ](#faq) | [Project layout](#structure) | [Docs](#docs) |

<a id="why"></a>
## Why RagForWriting

Writing tools that only generate text are easy to install and hard to trust: they do not know your sources, cannot show why a paragraph passed review, and lock you to one model vendor.

RagForWriting is built the other way around:

- **Knowledge first** — ingest documents, chunk and version them, retrieve evidence before writing
- **Review in the loop** — rule-based checks plus model-assisted review, with results kept alongside the draft
- **Models are swappable** — every task (rewrite, outline, review, continuation) maps to a provider/model pair in config
- **One gateway** — the frontend talks to a single API entry; services stay bounded and replaceable
- **Nothing hidden** — OpenAI-compatible endpoints mean existing SDKs and tools keep working

<a id="features"></a>
## Core capabilities

- **Microservice backend on FastAPI** — gateway, user, knowledge, writing, review, collaboration and model-hub services
- **React + Vite frontend** — writing, review and knowledge-base workflows in one workspace
- **Knowledge base pipeline** — import, chunk, retrieve, version; vectors live in Qdrant
- **Model hub** — routing, caching and usage metering over OpenAI-compatible providers
- **Collaboration-ready service layer** — real-time channel support behind the gateway
- **One-command startup** — `npm run dev` prepares env files, installs frontend deps, brings up Docker services and checks gateway health

<a id="architecture"></a>
## Architecture

The frontend calls the gateway; the gateway routes to business services. Services call the knowledge service and model hub when they need context or generation, and persist through PostgreSQL, Redis and Qdrant.

![Architecture](docs/images/architecture.svg)

Read the long-form description in [docs/architecture.en.md](docs/architecture.en.md) (Chinese: [docs/architecture.zh-CN.md](docs/architecture.zh-CN.md)).

<a id="quickstart"></a>
## Quick start

Requirements: **Node.js**, **Docker**, and Python 3.10+ if you run the backend outside Docker.

```bash
git clone https://github.com/facadefish/rag-for-writing.git
cd rag-for-writing
npm run dev          # yarn dev / pnpm dev work too
```

What the script does:

1. Creates `.env` from `.env.example` and `config/user.override.yaml` from its example if missing
2. Generates local secrets on first run
3. Installs missing frontend dependencies
4. Starts Docker Compose services and the backend
5. Waits for the gateway health check at `http://localhost:8000/health`

Open the app at **http://localhost:5173**.

Useful variants:

```bash
npm run dev:check     # preflight checks only
npm run dev:prepare   # prepare env files without starting anything
```

A fuller checklist and troubleshooting notes live in [docs/quick-start.zh-CN.md](docs/quick-start.zh-CN.md).

<a id="models"></a>
## Model routing

Copy the override template and fill in keys:

```bash
cp config/user.override.example.yaml config/user.override.yaml
```

Then set provider keys in `.env`:

```
OPENAI_API_KEY=...
DEEPSEEK_API_KEY=...
GLM_API_KEY=...
KIMI_API_KEY=...
CLAUDE_API_KEY=...
```

Map each task to a provider and model in `config/user.override.yaml`:

```
MODEL_PROVIDER_DEFAULT / MODEL_NAME_DEFAULT
MODEL_PROVIDER_CONTINUATION / MODEL_NAME_CONTINUATION
MODEL_PROVIDER_REWRITE / MODEL_NAME_REWRITE
MODEL_PROVIDER_OUTLINE / MODEL_NAME_OUTLINE
MODEL_PROVIDER_REVIEW / MODEL_NAME_REVIEW
```

Restart the services after changing the mapping. Missing keys only disable the providers that need them; local and OpenAI-compatible endpoints keep working.

<a id="api"></a>
## API surface

The model hub exposes OpenAI-compatible endpoints under `/v1`:

| Method | Path |
|---|---|
| POST | `/v1/chat/completions` |
| POST | `/v1/responses` |
| GET | `/v1/responses/{response_id}` |
| POST | `/v1/responses/{response_id}/cancel` |
| DELETE | `/v1/responses/{response_id}` |
| GET | `/v1/responses/{response_id}/input_items` |
| GET | `/v1/models` |
| GET | `/v1/models/{model_id}` |

The unified upstream client is [`backend/model_hub/services/openai_compatible_client.py`](backend/model_hub/services/openai_compatible_client.py); the compatibility spec is [docs/api/openai-compatibility-spec.zh-CN.md](docs/api/openai-compatibility-spec.zh-CN.md).

<a id="structure"></a>
## Project layout

```
backend/                FastAPI services
  gateway/              unified entry and routing
  user_service/         auth, users, permissions
  knowledge_service/    ingest, chunk, retrieve, versioning
  writing_service/      writing assistance and style flows
  review_service/       rule-based and model-assisted review
  collab_service/       real-time collaboration
  model_hub/            routing, cache, metering, OpenAI-compatible client
frontend/               React + TypeScript + Vite app
config/                 user.override.yaml and examples
docs/                   architecture, API spec, quick start, delivery notes
scripts/dev.mjs         one-command startup
docker-compose.yml      PostgreSQL, Redis, Qdrant, gateway, frontend
```

<a id="docs"></a>
## Documentation

- [Architecture (EN)](docs/architecture.en.md) · [架构说明（中文）](docs/architecture.zh-CN.md)
- [Quick start checklist](docs/quick-start.zh-CN.md)
- [OpenAI compatibility spec](docs/api/openai-compatibility-spec.zh-CN.md)
- [Model routing API](docs/api/model-routing-api.md)
- [Model adapter guide](docs/model-adapter-guide.md)
- [Configuration reference](docs/configuration.md)
- [Deployment with Docker Compose](docs/deployment/docker-compose.md)
- [User manual](docs/user/user-manual.md)
- [Changelog](CHANGELOG.md)

<a id="faq"></a>
## FAQ

**Q: Do I need API keys to start?**
No. The stack starts without them; generation and review features need at least one configured provider.

**Q: Which model providers work?**
Any OpenAI-compatible endpoint. OpenAI, DeepSeek, GLM, Kimi and Claude are wired as examples in the override file.

**Q: Do I need Docker?**
For the bundled PostgreSQL, Redis and Qdrant, yes. You can point the app at external instances through the env files instead.

**Q: Where does my data live?**
PostgreSQL, Redis and Qdrant run locally under Docker Compose; model calls go only to the providers you configure.

**Q: Is the API stable?**
The `/v1` endpoints follow OpenAI's shape and are covered by the compatibility spec. See [CHANGELOG.md](CHANGELOG.md) for changes.

<a id="license"></a>
## License

[MIT](LICENSE) — see also [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
