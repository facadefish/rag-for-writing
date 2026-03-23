# Contributing Guide

Thank you for your interest in contributing to RagForWriting.

## Development Setup
1. Fork and clone the repository.
2. Copy environment variables:
   - `cp .env.example .env`
3. Install backend dependencies:
   - `python -m pip install -r backend/requirements.txt`
4. Install frontend dependencies:
   - `cd frontend && npm install`
5. Start services:
   - `docker compose up --build`

## Branch Naming
- Feature: `feat/<short-topic>`
- Fix: `fix/<short-topic>`
- Docs: `docs/<short-topic>`
- Refactor: `refactor/<short-topic>`

## Commit Convention
Use Conventional Commits:
- `feat: add xxx`
- `fix: handle xxx`
- `docs: update xxx`
- `refactor: improve xxx`
- `test: add xxx`
- `chore: update xxx`

## Pull Request Process
1. Open an Issue first for non-trivial changes.
2. Keep each PR focused on one concern.
3. Ensure tests and build pass.
4. Fill in the PR template completely.
5. Wait for reviewer approval before merge.

## Quality Gates
- Backend tests pass: `python -m pytest -q`
- Frontend build passes: `cd frontend && npm run build`
- No secret, token, or private key is committed.

## Review Expectations
- At least one maintainer approval is required.
- Core modules may require two approvals.
- Requested changes should be addressed before merge.

## Good First Contributions
- Documentation improvements
- New tests for existing modules
- Bug fixes with reproducible cases

## Communication
- Questions and proposals should use GitHub Issues.
- Security issues should follow `SECURITY.md`.
