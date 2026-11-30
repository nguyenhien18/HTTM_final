@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Run setup.bat first.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" scripts/verify_v3.py
if errorlevel 1 (
  echo Verification failed. See results/v3/verification.json.
  pause
  exit /b 1
)
echo Verification passed. See results/v3/verification.json.
pause
