# Project rules

## Commits and authorship

- Do not create a commit until the user explicitly approves the exact staged diff and proposed commit message. Approval of the code change alone is not approval to commit.
- After approval, create the commit in this repository without asking again. Stage only files belonging to the approved change; preserve unrelated or pre-existing user changes. Do not push unless the user separately asks.
- Keep the repository's configured Git identity as the commit author; do not change Git identity configuration. Add a `Co-authored-by: Hermes Agent <email>` trailer so the user and Hermes receive authorship credit. If no Hermes co-author email has been configured or approved for this repository, ask the user for one before committing rather than inventing an address.
- Before requesting approval, inspect and present the exact staged diff and proposed commit message, and report relevant test results. After committing, verify the new commit and its authorship trailer.
