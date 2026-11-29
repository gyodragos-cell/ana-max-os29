# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 0.2.x   | :white_check_mark: |
| 0.1.x   | :white_check_mark: |

## Reporting a Vulnerability

If you discover a security vulnerability or evidence leak within ANA MAX OS29, please report it privately:

- **Email:** gyodragos@gmail.com
- **Maintainer:** Dragos (Project Architect & Operator)

Please do not open public GitHub issues for security-sensitive reports. We will acknowledge receipt within 24 hours and coordinate a validated fix.

## Local-First Security Architecture

ANA MAX OS29 is built on strict local-first, privacy-by-design principles:
1. **Loopback Confinement:** All core services (ANA MAX, MCP Bridge, Gateway, Tower Control) bind exclusively to `127.0.0.1`.
2. **Zero Cloud Telemetry:** No private database rows, local logs, or workspace snapshots are transmitted to external cloud endpoints.
3. **Secret Redaction:** `os29/redaction.py` strips API keys, tokens, credentials, and sensitive private file paths before persisting trace events.
4. **Bounded Policy Guard:** `os29/mcp_policy.py` enforces allowlists, strict tool timeouts, argument size caps, and default-deny policies.
5. **Fail-Closed Artifact Deployment:** The deployment pipeline stages only explicit, reviewed public HTML pages and assets.
