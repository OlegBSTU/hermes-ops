---
name: query-sysdesign-rag
description: "Use for cited local system-design guide answers."
version: 1.0.0
author: Hermes Agent + user
license: MIT
metadata:
  hermes:
    tags: [rag, architecture, retrieval, system-design]
---

# Query the system-design guide (local, repo-grounded)

## When to Use

Use when the user asks about AI/system architecture, trade-offs, repo concepts, or a module in `G:\modding\ai-system-design-guide`.

## Retrieval workflow

1. Query the local SQLite FTS5 index using the actual Windows venv interpreter: `G:/hermes-ops/pipelines/.venv/Scripts/python.exe G:/hermes-ops/rag-index/search_repo.py "<question or keywords>"`. The index and refresh scripts are under `G:/hermes-ops/rag-index/`.
2. Search by heading/module if named: include exact module names and important terms. If results are weak, run a second query with alternate terminology or inspect the referenced Markdown file directly.
3. Answer only claims supported by retrieved repo text. Distinguish repo statements from general inference; label an inference explicitly. If the repo does not substantiate a claim, say so rather than filling gaps from memory.
4. Cite each substantive claim with the exact Windows path and section heading, e.g. `G:\modding\ai-system-design-guide\06-retrieval-systems\05-hybrid-search.md` — “## Hybrid Search”. Include line ranges when the search output provides them.
5. Compare designs with the repo's stated criteria and trade-offs; do not assert a universal winner unless the source does.

## Local index

The lightweight hybrid keyword index is SQLite FTS5 at `G:\hermes-ops\rag-index\index.sqlite3`; it uses no external embeddings or network service. Search: `python G:/hermes-ops/rag-index/search_repo.py "query"`. Refresh: `python G:/hermes-ops/rag-index/index_repo.py --refresh`. The source repository remains authoritative; verify snippets in source when important.

## Boundaries

- Never modify or clone the source repo as part of answering a question.
- Never invent a citation, heading, quotation, result, or feature absent from the source.
- If the index is absent or stale, inspect source Markdown and report the index issue; rebuild only when useful.
- Include concise, directly relevant citations rather than a bibliography dump.
