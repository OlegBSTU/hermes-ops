# Local RAG index

`index.sqlite3` is a derived, local SQLite FTS5 keyword index of Markdown files under `G:/modding/ai-system-design-guide`. It contains extracted section chunks and their source relative paths and headings; it has no downloaded embeddings or external service dependencies. Source repository remains authoritative.

Build or incrementally refresh:

```bash
G:/hermes-ops/pipelines/.venv/Scripts/python.exe G:/hermes-ops/rag-index/index_repo.py
```

Search:

```bash
G:/hermes-ops/pipelines/.venv/Scripts/python.exe G:/hermes-ops/rag-index/search_repo.py "hybrid retrieval tradeoffs"
```

Weekly pull + re-index wrapper: `weekly_refresh.sh` (Git Bash) and `weekly_refresh.py` (Python). This updates the existing clone; it does not re-clone. Index files remain inside this folder.
