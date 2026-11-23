@echo off
setlocal
cd /d "%~dp0"
set GRAPH_BACKEND=sqlite
set LLM_PROVIDER=off
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" run.py
) else (
  python run.py
)
pause
