@echo off
setlocal EnableExtensions
cd /d "%~dp0.."
set PYTHONPATH=%CD%\runtime\site-packages;%PYTHONPATH%
python -m unittest discover -s tests -v
exit /b %ERRORLEVEL%
