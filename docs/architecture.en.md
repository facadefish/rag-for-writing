# Architecture Overview

## System Shape
RagForWriting follows a microservice-oriented architecture with an API gateway as the unified entry point.

## Core Services
- `gateway`: request routing and unified external API access
- `user_service`: authentication, authorization, and user management
- `knowledge_service`: knowledge base CRUD, document ingestion, chunking, retrieval
- `writing_service`: writing assistance and style-related generation flows
- `review_service`: review pipeline, rule-based and model-assisted analysis
- `model_hub`: model routing, cache, quality evaluation, usage metering
- `collab_service`: real-time collaboration channel support

## Request Flow
1. Frontend sends requests to `gateway`.
2. `gateway` routes requests to target business services.
3. Business services call `knowledge_service` and `model_hub` when needed.
4. `model_hub` selects providers and applies caching and metering.
5. Results are returned via gateway to frontend and may be broadcast by collaboration service.

## Data and Dependencies
- PostgreSQL: relational data persistence
- Redis: cache and transient state
- Qdrant: vector retrieval store
- OpenAI-compatible provider: model inference backend

## Frontend Structure
- `src/pages`: business pages
- `src/components`: reusable UI components
- `src/api/client.ts`: unified API client
- `src/app/router.tsx`: route composition

## Extension Principles
- Keep service boundaries stable and explicit.
- Add new model providers through unified config in `model_hub/services/openai_compatible_client.py`.
- Add new document import formats through `knowledge_service/services/importers`.
- Keep external contracts backward-compatible when possible.
