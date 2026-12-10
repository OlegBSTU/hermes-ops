#!/usr/bin/env python3
"""Pull the existing guide checkout and incrementally refresh its local index."""
from __future__ import annotations
import subprocess
import sys
from pathlib import Path

GIT = Path(r"G:/program/Git/cmd/git.exe")
REPO = Path(r"G:/modding/ai-system-design-guide")
INDEXER = Path(__file__).resolve().with_name("index_repo.py")


def main():
    if not (REPO / ".git").is_dir():
        raise SystemExit(f"Refusing to pull: expected existing Git clone at {REPO}")
    if not GIT.is_file():
        raise SystemExit(f"Git executable not found at the verified system path: {GIT}")
    pull = subprocess.run([str(GIT), "-C", str(REPO), "pull", "--ff-only"], text=True, capture_output=True)
    print(pull.stdout, end="")
    if pull.stderr:
        print(pull.stderr, end="", file=sys.stderr)
    if pull.returncode:
        raise SystemExit(pull.returncode)
    result = subprocess.run([sys.executable, str(INDEXER)], check=False)
    raise SystemExit(result.returncode)

if __name__ == "__main__":
    main()
