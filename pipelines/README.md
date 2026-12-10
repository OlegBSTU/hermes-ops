# AI Agent Pipeline Prototypes

Use one descriptive subfolder per experiment. Start from `templates/` and keep all environments and large artifacts on G:.

## Required experiment files
- `spec.md`
- `graph/flow.md`
- `eval_cases.json`
- `run_log.md`

## Model routing
Use the configured flagship reasoning model for orchestration, architecture, and ambiguity. Prefer a fast/low-cost model for bounded scraping/extraction, summarization, and bulk classification when available; escalate uncertain or consequential outputs. Record actual model/provider names and routing rationale. Current Hermes main model observed during setup: `z-ai/glm-5.3` via Nous Portal. No separate fast model was verified; select one only after checking configured provider availability.

## Python environment
Dedicated environment: `G:/hermes-ops/pipelines/.venv`.
Interpreter: `G:/hermes-ops/pipelines/.venv/Scripts/python.exe`.
Only pip is present initially; add project dependencies here, not to Hermes's C: installation.
