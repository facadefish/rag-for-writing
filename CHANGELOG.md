# Changelog

All notable changes to this project are documented in this file.

The format follows Keep a Changelog and semantic versioning.

## [Unreleased]
### Added
- Pending

### Fixed
- `split_text` rejects `overlap >= chunk_size` and non-positive `chunk_size` instead of looping forever.
- `cosine_similarity` computes a true cosine score, rejects mismatched vector dimensions, and `semantic_search` returns an empty list for non-positive `top_k`.
- Config validator output masks every provider API key, not only the OpenAI key.
- Review reports no longer duplicate enhancement-layer issues and honor the selected rule profile's `min_length`.
- README Python requirement corrected to 3.10+ (PEP 604 unions and `zip(strict=...)`).

## [1.0.0] - 2026-03-25
### Added
- OpenAI-compatible `/v1` model API endpoints, including chat completions, responses suite, and models.
- Unified model upstream client with shared auth, retry, error normalization, and streaming proxy.
- One-command project startup workflow with dependency auto-install and minimal configuration defaults.
- Standardized quick start and compatibility specification documents.

### Changed
- Model invocation path is unified to the OpenAI-compatible client and no longer depends on per-vendor adapters.
- Legacy `/api/v1/models/generate` is retained as a compatibility bridge over the unified invocation core.
- Documentation and architecture notes are aligned to the OpenAI-compatible integration baseline.

### Removed
- Per-vendor provider adapter modules under `backend/model_hub/services/providers/`.

## [0.1.0] - 2026-03-23
### Added
- Initial MVP architecture and service modules
- Frontend pages for writing, review, report, model center, and knowledge base
- Backend service decomposition and gateway routing
