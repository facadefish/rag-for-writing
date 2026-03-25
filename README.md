# RagForWriting

RagForWriting is an Agent-driven writing and review platform powered by knowledge retrieval and model routing.

[中文文档](./README.zh-CN.md)

## Highlights
- Microservice backend built on FastAPI
- React + Vite frontend for writing, review, and knowledge workflows
- Knowledge base ingestion, chunking, retrieval, and versioning
- Model hub for routing, caching, and usage metering
- Collaboration-ready service layer and API gateway

## Tech Stack
- Backend: Python, FastAPI, Pydantic
- Frontend: React, TypeScript, Vite
- Infra: Docker Compose, PostgreSQL, Redis, Qdrant

## Quick Start
1. Run one-command startup:
   - `npm run dev`
   - `yarn dev`
   - `pnpm dev`
2. Open demo page:
   - `http://localhost:5173`
3. Verify gateway health:
   - `http://localhost:8000/health`

Notes:
- Missing `.env` and `config/user.override.yaml` are auto-generated on first run
- Missing frontend dependencies are installed automatically
- Full checklist and troubleshooting guide: `docs/quick-start.zh-CN.md`

## OpenAI-Compatible Model Access
- Unified entry for upstream calls:
  - `backend/model_hub/services/openai_compatible_client.py`
- OpenAI-compatible endpoints in model hub:
  - `POST /v1/chat/completions`
  - `POST /v1/responses`
  - `GET /v1/responses/{response_id}`
  - `POST /v1/responses/{response_id}/cancel`
  - `DELETE /v1/responses/{response_id}`
  - `GET /v1/responses/{response_id}/input_items`
  - `GET /v1/models`
  - `GET /v1/models/{model_id}`
- Compatibility specification:
  - `docs/api/openai-compatibility-spec.zh-CN.md`

## Model Switching
1. Copy override template:
   - `cp config/user.override.example.yaml config/user.override.yaml`
2. Fill API keys in `.env`:
   - `OPENAI_API_KEY`, `DEEPSEEK_API_KEY`, `GLM_API_KEY`, `KIMI_API_KEY`, `CLAUDE_API_KEY`
3. Change provider/model mapping:
   - `MODEL_PROVIDER_DEFAULT`, `MODEL_NAME_DEFAULT`
   - `MODEL_PROVIDER_CONTINUATION`, `MODEL_NAME_CONTINUATION`
   - `MODEL_PROVIDER_REWRITE`, `MODEL_NAME_REWRITE`
   - `MODEL_PROVIDER_OUTLINE`, `MODEL_NAME_OUTLINE`
   - `MODEL_PROVIDER_REVIEW`, `MODEL_NAME_REVIEW`
4. Restart services:
   - `docker compose up --build -d`

## Verified Model Matrix
| Vendor | Verified Model | API Version / Endpoint | Required Permission | Cost Notes |
| --- | --- | --- | --- | --- |
| OpenAI | gpt-4o-mini | `/v1/chat/completions` | API key with model access | Token-based billing, pay-as-you-go |
| DeepSeek | deepseek-chat | `/v1/chat/completions` | API key with chat model scope | Token-based billing by input/output |
| GLM | glm-4-flash | `/api/paas/v4/chat/completions` | API key in BigModel console | Token-based billing by model tier |
| Kimi | moonshot-v1-8k | `/v1/chat/completions` | API key with Moonshot account quota | Token-based billing by context window |
| Claude | claude-3-5-sonnet-20241022 | `/v1/messages` | Anthropic API key and enabled model permission | Token-based billing by input/output |

## Permission and Pricing Notes
- Pricing changes over time and by region/account tier.
- Validate the latest unit price in each vendor console before production rollout.
- For OSS demo mode, the unified OpenAI-compatible client returns mock outputs if API key is not configured.

## Docker One-Command Experience
- `docker-compose.yml` includes optional model env variables and provider defaults.
- Optional override template: `docker-compose.models.example.yml`.
- You can run without API keys for mock mode:
  - `docker compose up --build`
- You can switch provider without code changes by editing `.env` and `config/user.override.yaml`.

## Repository Structure
- `backend/`: microservices and shared backend modules
- `frontend/`: web application
- `docs/`: architecture, deployment, and user docs
- `tests/`: unit, integration, load, and A/B test assets
- `examples/`: quickstart and usage examples

## Documentation
- 5-minute quick start (ZH): `docs/quick-start.zh-CN.md`
- Project structure guide: `docs/delivery/project-structure.md`
- Architecture (EN): `docs/architecture.en.md`
- 架构说明 (ZH): `docs/architecture.zh-CN.md`
- Routing Comparison & Migration: `docs/architecture/model-routing-comparison-and-migration.md`
- Model Access Guide: `docs/model-adapter-guide.md`
- Model Routing API: `docs/api/model-routing-api.md`
- OpenAI Compatibility Spec (ZH): `docs/api/openai-compatibility-spec.zh-CN.md`
- v1.0.0 Release Note (ZH): `docs/release/release-note-v1.0.0.zh-CN.md`
- Contributing: `CONTRIBUTING.md`
- Code of Conduct: `CODE_OF_CONDUCT.md`
- Security Policy: `SECURITY.md`
- Governance: `GOVERNANCE.md`
- Release Plan: `docs/release/open-source-readiness-plan.md`

## Development
- Backend tests: `python -m pytest -q`
- Frontend build: `cd frontend && npm run build`
- Routing layer coverage gate:
  - `python -m pytest tests/unit tests/integration --cov=backend.model_hub.routing --cov-report=term --cov-fail-under=80`
- OpenAI compatibility tests:
  - `python -m pytest tests/unit/test_openai_compatible_client.py -q`
  - `python -m pytest tests/integration/test_openai_compat_endpoints.py -q`
  - `python -m pytest tests/integration/test_model_generate_endpoint.py -q`
- k6 benchmark:
  - `k6 run tests/load/k6/model-routing-benchmark.js --summary-export=tests/load/k6/model-routing-summary.json`

## License
This project is licensed under the MIT License. See `LICENSE`.
