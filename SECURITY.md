# Security Policy

## Supported Versions
Security fixes are provided for the latest `main` branch and the latest tagged release.

## Reporting a Vulnerability
- Do not disclose security vulnerabilities publicly in Issues.
- Report privately to project maintainers with:
  - A clear description of the vulnerability
  - Reproduction steps or proof of concept
  - Potential impact and affected scope
- You will receive an initial response within 3 business days.

## Response Process
1. Confirm receipt and triage severity.
2. Reproduce and validate the issue.
3. Prepare and test a fix.
4. Coordinate disclosure and publish a security advisory.

## Secret Management
- Never commit secrets, private keys, access tokens, or credentials.
- Use `.env.example` as a template and keep `.env` local only.
- Rotate keys immediately if accidental exposure is suspected.
