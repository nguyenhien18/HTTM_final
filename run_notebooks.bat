@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\jupyter-lab.exe" (
    echo Hay chay setup_notebooks.bat de cai JupyterLab va kernel cua du an.
    exit /b 1
)
".venv\Scripts\python.exe" -m jupyterlab notebooks
