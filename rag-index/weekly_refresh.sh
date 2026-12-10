#!/usr/bin/env bash
set -euo pipefail
PYTHON='G:/hermes-ops/pipelines/.venv/Scripts/python.exe'
"$PYTHON" 'G:/hermes-ops/rag-index/weekly_refresh.py'
