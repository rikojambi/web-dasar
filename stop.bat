@echo off
setlocal EnableExtensions
cd /d "%~dp0"
if not exist data\webdevlab.pid (
  echo PID file tidak ditemukan. Server mungkin tidak berjalan.
  exit /b 0
)
set /p PID=<data\webdevlab.pid
if "%PID%"=="" (
  echo PID kosong.
  del data\webdevlab.pid >nul 2>nul
  exit /b 0
)
echo Menghentikan WEBDEV CLASSROOM LAB (PID %PID%) ...
taskkill /PID %PID% /T /F >nul 2>nul
del data\webdevlab.pid >nul 2>nul
echo Selesai.
exit /b 0
