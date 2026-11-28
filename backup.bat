@echo off
setlocal EnableExtensions
cd /d "%~dp0"
set PYTHONPATH=%CD%\runtime\site-packages;%PYTHONPATH%
python scripts\backup.py %*
if errorlevel 1 (
  echo Backup gagal.
  pause
  exit /b 1
)
pause
