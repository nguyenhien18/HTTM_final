@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    echo Chua co .venv. Hay chay setup_full.bat truoc.
    exit /b 1
)
".venv\Scripts\python.exe" -m pip install -r requirements-notebooks.txt
if errorlevel 1 exit /b 1
".venv\Scripts\python.exe" -m ipykernel install --sys-prefix --name dialearn-mas --display-name "Python (DiaLearn MAS)"
