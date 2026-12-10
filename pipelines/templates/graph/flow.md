# Pipeline graph / flow

Describe the graph in text or Mermaid.

```mermaid
flowchart TD
  A[Input + trust classification] --> B[Orchestrator: validate and plan]
  B --> C[Bounded low-cost worker tasks]
  C --> D[Validate outputs against schema and evidence]
  D -->|pass| E[Human approval for consequential action]
  D -->|fail / uncertain| F[Escalate to flagship reasoning model]
  F --> D
  E --> G[Commit result / record run]
```

## Node contracts
| Node | Input | Output | Model/tool | Timeout/retry | Failure path |
|---|---|---|---|---|---|
| Input validation | | | | | |
| Orchestrator | | | | | |
| Worker(s) | | | | | |
| Validator | | | | | |
| Human approval | | | | | |

## State and idempotency
- Durable state:
- Deduplication key:
- Safe replay behavior:
- Side effects requiring explicit approval:
