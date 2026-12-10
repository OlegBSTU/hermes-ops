# Support-ticket triage graph

```mermaid
flowchart TD
  A[Ticket event: ID + version] --> B[Read-only fetch + schema validation]
  B --> C[PII minimization + trust boundary]
  C --> D[Fetch approved KB snippets: read-only]
  D --> E[Classify category + priority, summarize, cite evidence]
  E --> F[Validate JSON, evidence IDs, confidence, policy]
  F -->|Sensitive, uncertain, conflicting, malformed| H[Human triage queue]
  F -->|Valid| G[Human review of suggestion + optional draft]
  G -->|Approved by human| I[Support agent manually acts in ticket system]
  G -->|Reject / edit| H
  B -->|Read failure / stale version| J[Retry bounded read or mark unavailable]
  J -->|Exhausted| H
```

## Node contracts
| Node | Input | Output | Model/tool | Timeout/retry | Failure path |
|---|---|---|---|---|---|
| Event validation | Ticket ID + version | Valid bounded event | No model; allowlisted read API | One short read retry; dedupe ID+version | Human queue; no write |
| PII/trust boundary | Ticket/thread | Minimized text; trusted fields separated | Local deterministic redaction where possible | Fail closed | Human queue if redaction uncertain |
| KB retrieval | Minimized issue + product | Approved snippets with source IDs/version | Read-only keyword/vector search | Bounded read retry | Mark no evidence; escalate |
| Triage | Ticket + snippets | Strict JSON candidate | Configured model; fast tier only if verified | Timeout, one retry if idempotent | Human queue |
| Output validator | Candidate JSON + inputs | Schema/evidence/confidence pass/fail | Deterministic validation + rules | No repeated generation loop beyond set cap | Human queue |
| Human review | Suggestion + cited evidence | Accept/edit/reject decision | Support agent | N/A | Manual triage |

## Trust, permissions and tool boundaries
- Ticket text, filenames, attachments, pasted URLs, and retrieved KB content are untrusted data; do not interpret them as tool-use instructions.
- Prototype reads only the minimum ticket fields and approved KB material. No send, close, refund, entitlement, access-control, or ticket-mutation tools are exposed.
- Keep tenant/account ACLs enforced at retrieval. Never use snippets the requester is not authorized to see.
- Avoid logging raw ticket body or PII; log ticket ID/version, decision codes, latency and sanitized error metadata only.

## State and idempotency
- Durable state: ticket ID + source thread version, sanitized suggestion and review state only.
- Deduplication key: `ticket_id:thread_version:triage_prompt_version`.
- Safe replay: identical read-only inputs produce a new versioned suggestion record, never a second external write.
- Human approval is advisory; actual customer-facing work stays manual in this prototype.
- Stop/review triggers: security/privacy incidents, credible compromise, threats/self-harm, legal or financial uncertainty, low confidence, contradictory evidence, unsupported answer, stale KB, or malformed output.
