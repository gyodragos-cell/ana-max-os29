# Changelog

## [0.2.1] - 2026-11-29 — Multi-Agent Operational Continuity & Hardened QA

### Added
- **4-Agent Operational Ecosystem Attribution:** Explicit recognition of the heterogeneous collective collaborating on shared SQLite memory (`os29.db`): Dragos (Architect & Operator), Antigravity / Gemini (Runtime & Recovery), ChatGPT GPT-6.2 (Reasoning & Diagnosis), Codex (CLI & Codebase Refactoring), and Qwen2.5-Coder 7B (Offline / Local Model).
- **The 5 Pillars of Operational Continuity:** Documented architectural solution for why passive shared memory (RAG/Vector DBs) alone fails without operational continuity guarantees:
  1. Immutable Evidence Receipts (`command` + `exit_code: 0` + `stdout`).
  2. Zero-Context Hash-Chained Handoffs (`work_unit_integrity`).
  3. Liveness Heartbeats & Agent Availability Intelligence (`AVAILABLE`, `BUSY`, `STALE` >300s).
  4. Automatic Dependency Reconciliation.
  5. Preflight Environment Drift Verification.
- **Visual Architecture & Identity:** Embedded `multi-agent-architecture.svg` and generated multi-resolution professional favicon suite (`favicon.svg`, `favicon.ico`).
- **SECURITY.md:** Formal local-first responsible disclosure policy and security boundaries.
- **Contract Verification:** Added `tests/test_portfolio_release_contracts.py` ensuring deployed assets and favicon links are verified before release.

### Fixed
- **Favicon 404:** Created professional ANA MAX OS29 favicon and linked across all portfolio HTML pages.
- **Asset Pipeline:** Hardened `.github/workflows/static.yml` to stage explicit, approved visual assets (`multi-agent-architecture.svg`, `favicon.ico`, `favicon.svg`) without wildcard leakage.
- **Second-Boundary Race Condition:** Resolved time-drift flakiness in `tests/test_quality_first_gate.py` by monkeypatching `datetime.now` alongside `uuid4`.
- **E2E Contract Synchronization:** Aligned `tests/e2e/deployment-contract.spec.js` with the explicit approved asset staging pipeline.

### Disambiguated
- Separated distinct verification metrics: **37** genesis baseline tests (19 Oct 2026), **51** public portfolio tests, **112** public Core tests, **433** ONNX semantic bugfix milestone tests (22 Nov 2026), and **576** active PC1313 private laboratory regression tests (29 Nov 2026).
- Clarified package identity: `ana-max-os29` v0.2.1 (full operational intelligence showcase) vs `os29-core` v0.1.0 (standalone lightweight library).
- Refined Codex label to `Codex (CLI / Codebase Refactoring)` to distinguish local CLI operations from cloud endpoints.

---

## 2026-10-20 — OS29-only public source tree

- Published the isolated OS29 core, integrations, tests and selected technical documentation.
- Reorganized the premium portfolio under `site/portfolio/`; GitHub Pages stages only the approved HTML pages.
- Added separate OS29 pytest/compile/Frida-JS CI and browser Playwright E2E workflows.
- Excluded runtime SQLite databases, logs, artifacts, browser profiles, caches, local target IDs, private memory sources and machine-specific MCP configuration.
- Preserved a recoverable branch of the prior mixed repository: `archive/pre-os29-clean-rebuild-2026-10-20`.
- GitHub Pages artifacts use a run- and attempt-specific name shared by the upload and deploy actions. Only the main branch can deploy the portfolio.
- Pages deployment waits for the exact uploaded artifact to be visible, with a bounded timeout and duplicate detection.
