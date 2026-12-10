#!/usr/bin/env python3
"""Search the local SQLite FTS5 system-design guide index with grounded citations."""
from __future__ import annotations
import argparse
import re
import sqlite3
from pathlib import Path

DB = Path(__file__).resolve().parent / "index.sqlite3"
TOKEN = re.compile(r"[\w.-]+", re.UNICODE)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="+", help="keywords or question")
    parser.add_argument("--limit", type=int, default=8)
    args = parser.parse_args()
    if not DB.is_file():
        raise SystemExit(f"Index not found: {DB}. Run index_repo.py first.")
    terms = TOKEN.findall(" ".join(args.query))
    if not terms:
        raise SystemExit("Query contains no searchable terms.")
    # Quote each term to keep punctuation from becoming FTS syntax; OR supports recall.
    expression = " OR ".join('"' + term.replace('"', '""') + '"' for term in terms)
    with sqlite3.connect(DB) as con:
        con.row_factory = sqlite3.Row
        try:
            rows = con.execute("SELECT path,relpath,heading,body,start_line,end_line,bm25(chunks,0,0,5,1) AS rank FROM chunks WHERE chunks MATCH ? ORDER BY rank LIMIT ?", (expression, args.limit)).fetchall()
        except sqlite3.OperationalError as exc:
            raise SystemExit(f"Search failed: {exc}\nFTS query: {expression}")
    print(f"Query: {' '.join(args.query)} | matches: {len(rows)}")
    for i, row in enumerate(rows, 1):
        snippet = re.sub(r"\s+", " ", row["body"]).strip()
        if len(snippet) > 1100:
            snippet = snippet[:1100].rsplit(" ", 1)[0] + " …"
        print(f"\n[{i}] {row['path']}:{row['start_line']}-{row['end_line']}\n    Section: {row['heading']}\n    {snippet}")
    if not rows:
        print("No matches. Try a broader query or inspect the source Markdown directly.")

if __name__ == "__main__":
    main()
