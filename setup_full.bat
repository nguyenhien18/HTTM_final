@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" python -m venv .venv
if errorlevel 1 goto failed
".venv\Scripts\python.exe" -m pip install -r requirements-lock.txt
if errorlevel 1 goto failed
if not exist ".env" copy /y ".env.example" ".env" >nul
".venv\Scripts\python.exe" scripts/services.py install
if errorlevel 1 goto failed
".venv\Scripts\python.exe" scripts/services.py start
if errorlevel 1 goto failed
".venv\Scripts\python.exe" scripts/services.py wait --skip-model-check
if errorlevel 1 goto failed
".venv\Scripts\python.exe" scripts/services.py models
if errorlevel 1 goto failed
echo Setup complete. Run run_full.bat.
pause
exit /b 0
:failed
echo Setup failed. Check Python 3.12/3.13, Java 21, network and .runtime-v2 logs.
pause
exit /b 1
