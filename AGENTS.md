# Project rules

## Commits and authorship

- Do not ask the user to approve file writes or commits. Commit changes automatically after the relevant checks pass, including large or critical changes.
- For any commit, stage only files belonging to that change; preserve unrelated or pre-existing user changes. Push committed changes to the configured origin after relevant checks pass, unless the user explicitly says not to push. Before pushing, fetch and inspect upstream state; after pushing, verify the remote branch points to the intended commit. Never force-push without explicit user authorization.
- Hermes is the sole commit author: use a repository-configured `Hermes Agent` Git identity and do not add a user co-author or co-author trailer. Never use the user's identity as author or invent an email. If a Hermes Agent identity is not configured, finish the code change but pause the commit and request the missing identity details; do not ask for commit approval.
- After each commit, verify the commit contents and that its author is Hermes Agent.

## GitHub access

- Use the authenticated `gh` CLI for GitHub work in this repository. Before GitHub operations, check `gh auth status`; use `gh` for GitHub API and repository tasks.
- For Git network operations (`fetch`, `push`, etc.), route credentials through `gh auth git-credential` instead of the configured Git Credential Manager, which may be inaccessible in the Hermes runtime. For example: `git -c credential.helper= -c credential.helper='!gh auth git-credential' push origin <branch>`.
