# Run log

Append one entry per real run. Never synthesize outcomes.

## 2026-12-10 — Scaffold initialized (no agent run)
- Prototype version: 0.1.0
- Environment: `G:\hermes-ops\pipelines\.venv\Scripts\python.exe` (Python version verified at setup; only pip installed, no prototype dependencies)
- Configured model: Hermes main model observed during setup: `z-ai/glm-5.3` via Nous Portal. No fast-tier model verified; no model calls executed for this scaffold.
- Dataset/eval set: 8 illustrative synthetic cases in `eval_cases.json`; not human-labeled and not an evaluation dataset.
- Results: Not run. No tickets processed; no accuracy, safety, latency, or cost results exist.
- Failures / decisions: Scaffold-only, read-only, human-reviewed; no external service integrations.
- Next experiment: define priority policy and JSON schema with support owner; assemble consented/de-identified labeled tickets; implement deterministic validator and mock read-only adapter; evaluate against human baseline before any live connection.
