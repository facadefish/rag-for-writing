# Governance

## Project Roles
- Maintainer: reviews architecture-impacting changes, release management, and policy updates
- Reviewer: reviews pull requests and validates quality gates
- Contributor: proposes and submits changes via issues and pull requests

## Decision Model
- Minor changes: resolved by maintainer consensus in pull requests
- Major changes: discussed in issues with proposal context and impact analysis
- Breaking changes: require explicit maintainer approval and migration notes

## Repository Protection Rules
- Direct push to `main` is disabled
- All pull requests require passing CI checks
- At least one approval is required before merge

## Release Ownership
- Maintainers create and approve version tags
- Release notes must include highlights, fixes, and breaking changes

## Conflict Resolution
- Prefer transparent discussion in issues and pull requests
- If unresolved, maintainers make final decisions aligned with project goals
