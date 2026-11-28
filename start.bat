@echo off
setlocal EnableExtensions
cd /d "%~dp0"
set PYTHONPATH=%CD%\runtime\site-packages;%PYTHONPATH%
set WEBDEVLAB_HOST=127.0.0.1
set WEBDEVLAB_PORT=5000
set WEBDEVLAB_OPEN_BROWSER=1

if not exist data mkdir data
if exist data\webdevlab.pid (
  echo Server mungkin sudah berjalan. Jalankan stop.bat dulu jika perlu.
)

echo Menjalankan WEBDEV CLASSROOM LAB di http://127.0.0.1:5000 ...
start "WEBDEV_CLASSROOM_LAB" /min python run.py
echo Server dimulai. Jika browser tidak terbuka, buka http://127.0.0.1:5000
exit /b 0
