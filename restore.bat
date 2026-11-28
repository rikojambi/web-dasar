@echo off
setlocal EnableExtensions
cd /d "%~dp0"
set PYTHONPATH=%CD%\runtime\site-packages;%PYTHONPATH%
python scripts\restore.py %*
if errorlevel 1 (
  echo Restore gagal.
  pause
  exit /b 1
)
pause
