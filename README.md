# Hermes Ops Workspace

Local workspace root: `G:\hermes-ops\`.

- `pipelines/` — agent experiment templates, prompt library, eval notes/logs and G:-hosted `.venv`.
- `tasks/` — daily plan, backlog, done log and weekly review.
- `rag-index/` — local SQLite FTS5 section index, search/refresh and weekly pull scripts for the existing system-design guide clone.
- `clients/` — location-neutral public client lead lists, draft outreach templates, CSV pipeline, and source-yield/eligibility log. The daily scan is bounded and never sends outreach.
- `skills/` — local copies of reusable skill definitions, also registered under the active Hermes profile.

See each folder and the active Hermes cron list for operating details. Keep credentials in Hermes's credential store; do not place secrets in this workspace.

## Client research

The [daily discovery pass](clients/SOURCE_MAP.md#daily-discovery) checks TED, Hacker News and WordPress Jobs RSS. Feed matches are not leads: verify the original buyer request and document the six checks before qualifying it.

The scan does not target, filter, rank, or report prospects by location. It screens plausible public requests for current status, explicit paid contractor/vendor invitation, scope fit, source/response-route permission, contractual participation eligibility, sanctions/KYC, and documented payment support. If an official rule depends on geographic facts, mark that check unknown unless verified; do not guess or disclose location. Login-gated notices and rules remain unknown until reviewed. Qualified, conditional, discovery, and not-qualified requests are reported separately, with blockers and unmeasured counts called out. Do not contact or message prospects.