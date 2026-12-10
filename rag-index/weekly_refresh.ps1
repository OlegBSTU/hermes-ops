$ErrorActionPreference = 'Stop'
$Git = 'G:\program\Git\cmd\git.exe'
$Python = 'G:\hermes-ops\pipelines\.venv\Scripts\python.exe'
& $Git -C 'G:\modding\ai-system-design-guide' pull --ff-only
if ($LASTEXITCODE -ne 0) { throw "Git pull failed with exit code $LASTEXITCODE" }
& $Python 'G:\hermes-ops\rag-index\index_repo.py'
if ($LASTEXITCODE -ne 0) { throw "RAG re-index failed with exit code $LASTEXITCODE" }
