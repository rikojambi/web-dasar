@echo off
setlocal EnableExtensions
cd /d "%~dp0"
echo ================================================
echo   WEBDEV CLASSROOM LAB - INSTALLER
echo ================================================
echo.

where python >nul 2>nul
if errorlevel 1 (
  echo [ERROR] Python tidak ditemukan. Install Python 3.10+ dan centang "Add to PATH".
  pause
  exit /b 1
)

if not exist runtime\site-packages mkdir runtime\site-packages
if not exist data mkdir data
if not exist projects mkdir projects
if not exist backups mkdir backups

echo [1/5] Menginstal dependensi Python ke runtime\site-packages ...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt --target runtime\site-packages
if errorlevel 1 (
  echo [ERROR] Gagal menginstal dependensi Python. Periksa koneksi internet.
  pause
  exit /b 1
)

echo [2/5] Menyiapkan aset frontend lokal ...
set PYTHONPATH=%CD%\runtime\site-packages;%PYTHONPATH%
python scripts\prepare_offline_assets.py
if errorlevel 1 (
  echo [WARNING] Sebagian aset gagal disiapkan. Cek koneksi internet lalu jalankan ulang.
)

echo [3/5] Menginisialisasi database ...
python scripts\init_db.py
if errorlevel 1 (
  echo [ERROR] Gagal inisialisasi database.
  pause
  exit /b 1
)

echo [4/5] Menyiapkan folder kerja ...
if not exist projects\live\default mkdir projects\live\default
if not exist projects\php\default\public mkdir projects\php\default\public
if not exist projects\students mkdir projects\students

echo [5/5] Pemeriksaan PHP ...
if exist runtime\php\php.exe (
  runtime\php\php.exe -v
) else (
  echo [INFO] PHP runtime belum ditemukan di runtime\php. Fitur PHP Lab butuh PHP 8.x.
  echo        Anda bisa menaruh PHP NTS x64 di folder runtime\php.
)

echo.
echo ================================================
echo   INSTALASI SELESAI
echo   Jalankan start.bat untuk membuka aplikasi.
echo ================================================
pause
