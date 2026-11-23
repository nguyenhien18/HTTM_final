@echo off
cd /d "%~dp0"
if exist ".runtime-v2\ollama\ollama.exe" (
  call run_full.bat
) else (
  call run_local.bat
)
