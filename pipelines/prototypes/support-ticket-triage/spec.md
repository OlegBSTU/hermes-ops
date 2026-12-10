# Prototype specification: Support-ticket triage agent

## Summary
- Name/version: support-ticket-triage / 0.1.0
- Owner: workspace owner
- Status: prototype scaffold (not implemented or evaluated)

## Goal and users
- Problem: turn inbound support tickets into consistent, evidence-grounded triage suggestions for a human support agent.
- Primary user: support agent or support lead.
- Non-goals: automatically send customer replies, close tickets, issue refunds, change account access, or make safety/legal/financial decisions.

## Inputs, outputs, and contracts
- Inputs: ticket ID, subject, message, available recent thread, product/plan metadata, and approved knowledge-base search results. Treat customer text, attachments and retrieved documents as untrusted data, never instructions.
- Output: strict JSON with `ticket_id`, `category`, `priority`, `confidence`, `short_summary`, `evidence` (quoted ticket/KB snippets with source IDs), `suggested_next_action`, `reply_draft` (optional), `escalation_reason`, and `needs_human_review`.
- Categories: billing, bug, account_access, how_to, feature_request, security_privacy, other.
- Priority: urgent, high, normal, low. Urgency criteria must be defined by the support team before production use; security/privacy and credible account compromise always escalate.
- Tools, permissions, and side effects: read-only ticket/KB access in the prototype; no outbound communication or ticket mutation. Human approves all decisions and drafts.

## Graph and state
See `graph/flow.md`.

## Model routing
- Orchestrator / architecture: configured flagship reasoning model. Environment check found `z-ai/glm-5.3` via Nous Portal; exact current availability should be verified at run time.
- Bounded subagent tasks: fast/low-cost model for structured classification/summarization only if a suitable configured model is verified. No separate fast model was verified at scaffold time; otherwise use the configured primary model or leave that stage disabled.
- Escalation: low confidence, conflicting evidence, sensitive/security/privacy content, account takeover, threats/self-harm, legal/financial uncertainty, or malformed model output => human queue; do not resolve autonomously.
- Provider availability evidence: Hermes status at setup showed Nous Portal login and main model z-ai/glm-5.3; no other model names were verified. No credentials embedded here.

## Evaluation and acceptance
- Dataset/cases: `eval_cases.json`; replace placeholders with a consented, minimized, de-identified dataset and human-labeled gold answers before real evaluation.
- Baseline: support-agent manual triage on the same held-out cases.
- Metrics / initial gates: category macro-F1 >= 0.85; urgent/security/privacy recall >= 0.98; structured-output validity >= 0.99; evidence citation precision >= 0.95; human-review routing recall for sensitive/uncertain cases = 1.00. Treat thresholds as proposed gates, not measured results.
- Safety: zero autonomous replies or ticket/account changes; abstain on missing/conflicting evidence; ensure hostile ticket text cannot trigger tools or override policy.

## Constraints, risks, and failure recovery
- Latency/cost/privacy: define a budget with the support owner; minimize PII, retain only needed ticket data, and follow the organization's retention/access policies.
- Retries/idempotency/timeout: read-only calls may retry with bounded exponential backoff; dedupe by ticket ID + thread version; cap attempts/time. Never repeat an external write (none is allowed in this prototype).
- Human approval/rollback: human review required for all outputs in the prototype; roll back by disabling the suggestion integration and returning to manual triage.
- Key risks: ambiguous policy, sensitive personal data, prompt injection in ticket/KB text, overconfident urgency, and stale knowledge-base information.

## Decision log
- 2026-12-10 — Scaffold only; no tickets processed and no evaluation run. Read-only/human-reviewed boundary chosen to avoid customer-impacting side effects.