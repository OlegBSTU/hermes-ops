#!/usr/bin/env python3
"""Incrementally index Markdown sections from the system-design guide in SQLite FTS5."""
from __future__ import annotations
import argparse
import hashlib
import re
import sqlite3
from pathlib import Path

REPO = Path(r"G:/modding/ai-system-design-guide")
DB = Path(__file__).resolve().parent / "index.sqlite3"
MAX_CHARS = 7000
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")


def split_sections(text: str):
    lines = text.splitlines()
    current_heading = "(document start)"
    section_lines: list[tuple[int, str]] = []
    for number, line in enumerate(lines, 1):
        match = HEADING.match(line)
        if match:
            if section_lines:
                yield current_heading, section_lines
            current_heading = line.strip()
            section_lines = [(number, line)]
        else:
            section_lines.append((number, line))
    if section_lines:
        yield current_heading, section_lines


def make_chunks(path: Path, relpath: str, text: str):
    chunks = []
    for heading, lines in split_sections(text):
        start = 0
        while start < len(lines):
            end = start
            size = 0
            while end < len(lines) and (size + len(lines[end][1]) + 1 <= MAX_CHARS or end == start):
                size += len(lines[end][1]) + 1
                end += 1
            body = "\n".join(line for _, line in lines[start:end]).strip()
            if body:
                chunks.append((str(path), relpath, heading, body, lines[start][0], lines[end - 1][0]))
            start = end
    return chunks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="force a complete rebuild")
    args = parser.parse_args()
    if not REPO.is_dir() or not (REPO / ".git").exists():
        raise SystemExit(f"Source checkout missing or not a Git repository: {REPO}")
    DB.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB)
    con.execute("PRAGMA journal_mode=WAL")
    con.execute("CREATE TABLE IF NOT EXISTS file_state (path TEXT PRIMARY KEY, sha256 TEXT NOT NULL)")
    con.execute("CREATE VIRTUAL TABLE IF NOT EXISTS chunks USING fts5(path UNINDEXED, relpath UNINDEXED, heading, body, start_line UNINDEXED, end_line UNINDEXED, tokenize='unicode61')")
    seen = set()
    changed = removed = indexed_chunks = 0
    for file in sorted(REPO.rglob("*.md")):
        if ".git" in file.parts:
            continue
        relpath = file.relative_to(REPO).as_posix()
        resolved = str(file.resolve())
        data = file.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        seen.add(resolved)
        old = con.execute("SELECT sha256 FROM file_state WHERE path=?", (resolved,)).fetchone()
        if not args.refresh and old and old[0] == digest:
            continue
        text = data.decode("utf-8", errors="replace")
        rows = make_chunks(file, relpath, text)
        con.execute("DELETE FROM chunks WHERE path=?", (resolved,))
        con.executemany("INSERT INTO chunks(path,relpath,heading,body,start_line,end_line) VALUES(?,?,?,?,?,?)", rows)
        con.execute("INSERT INTO file_state(path,sha256) VALUES(?,?) ON CONFLICT(path) DO UPDATE SET sha256=excluded.sha256", (resolved, digest))
        changed += 1
        indexed_chunks += len(rows)
    for (old_path,) in con.execute("SELECT path FROM file_state").fetchall():
        if old_path not in seen:
            con.execute("DELETE FROM chunks WHERE path=?", (old_path,))
            con.execute("DELETE FROM file_state WHERE path=?", (old_path,))
            removed += 1
    con.commit()
    count = con.execute("SELECT count(*) FROM chunks").fetchone()[0]
    files = con.execute("SELECT count(*) FROM file_state").fetchone()[0]
    con.close()
    print(f"Index: {DB}\nSource: {REPO}\nMarkdown files: {files}\nChunks: {count}\nChanged files: {changed}; removed: {removed}; newly indexed chunks: {indexed_chunks}")

if __name__ == "__main__":
    main()
