@echo off
setlocal
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" goto install
where py >nul 2>nul
if errorlevel 1 goto fallback
py -3 -m venv .venv
if errorlevel 1 goto failed
goto install
:fallback
python -m venv .venv
if errorlevel 1 goto failed
:install
".venv\Scripts\python.exe" -m pip install -r requirements-lock.txt
if errorlevel 1 goto failed
echo Setup complete. Double-click run.bat, then open http://127.0.0.1:8000
pause
exit /b 0
:failed
echo Setup failed. Install Python 3.12 or 3.13 and check your Internet connection.
pause
exit /b 1
