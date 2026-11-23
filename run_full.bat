@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Run setup_full.bat first.
  pause
  exit /b 1
)
if not exist ".env" copy /y ".env.example" ".env" >nul
set GRAPH_BACKEND=neo4j
set LLM_PROVIDER=ollama
".venv\Scripts\python.exe" scripts/services.py start
if errorlevel 1 goto failed
".venv\Scripts\python.exe" scripts/services.py wait
if errorlevel 1 goto failed
".venv\Scripts\python.exe" run.py
pause
exit /b 0
:failed
echo Services are not ready. See .runtime-v2 logs or run setup_full.bat.
pause
exit /b 1
