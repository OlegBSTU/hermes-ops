---
name: prototype-agent-pipeline
description: "Use to design and evaluate AI agent pipeline prototypes."
version: 1.0.0
author: Hermes Agent + user
license: MIT
metadata:
  hermes:
    tags: [agents, pipeline, prototyping, evaluation]
---

# Prototype an AI agent pipeline

## When to Use

Use when specifying, building, or evaluating an AI agent pipeline.

Workspace: `G:\hermes-ops\pipelines\`. Start each experiment in its own descriptive folder; copy the standard `templates/` artifacts, then customize them.

## Required artifacts

Every prototype must include:
- `spec.md`: goal, users, inputs/outputs, success metrics, constraints, risks, acceptance criteria, and explicit non-goals.
- `graph/flow.md`: stages/nodes, edges, state/contracts, retries/timeouts, human approval points, and failure paths.
- `eval_cases.json`: machine-readable cases with input, expected behavior, scoring rubric, and safety checks.
- `run_log.md`: timestamp, version/config, model/provider, dataset/eval set, results, failures, decisions, and next experiment. Never fabricate run results.

## Model routing

Use the configured flagship reasoning model for orchestration, architecture, ambiguity resolution, and high-stakes decisions. Route bounded, parallelizable, low-risk work (bulk classification, scraping/extraction, summarization, formatting) to a fast, lower-cost model where the provider supports it. Use stronger models for uncertain outputs or escalation. Select model names from the user's actual configured/provider options; do not invent availability or hard-code credentials. Record model, provider, and routing rationale in `spec.md` and every run log.

## Build and evaluate

1. Define a narrow baseline and measurable acceptance thresholds before implementation.
2. Make tool boundaries, untrusted inputs, permissions, retry/idempotency behavior, and human review explicit in the graph.
3. Include normal, edge, adversarial, and failure cases in `eval_cases.json`; use representative examples without real secrets or unnecessary personal data.
4. Run the smallest safe experiment, record real outputs in `run_log.md`, compare against baseline, and change one major variable at a time.
5. Do not claim production readiness from a successful happy-path demo; list limitations and rollback strategy.

## Environment

Current venv: `G:\hermes-ops\pipelines\.venv\Scripts\python.exe`. On this Hermes-managed Windows host the active Hermes Python's pip environment began with pip alone; use the G:-hosted venv for prototypes and verify actual package/model availability before assuming a fast tier is configured.
