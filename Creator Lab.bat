@echo off
chcp 65001 >nul
title Creator Lab for CapCut
cd /d "%~dp0"
set "PYTHONIOENCODING=utf-8"
where python >nul 2>nul
if errorlevel 1 (
  echo.
  echo  Python tidak ditemukan di PATH. Install Python 3.10+ lalu jalankan lagi file ini.
  echo.
  pause
  exit /b 1
)
echo.
echo  Menjalankan Creator Lab for CapCut UI...
echo  Browser akan terbuka otomatis di http://127.0.0.1:8765
echo  Tutup jendela ini (atau Ctrl+C) untuk menghentikan server.
echo.
python -m creator_lab ui
if errorlevel 1 (
  echo.
  echo  Gagal menjalankan UI. Pastikan dependensi terpasang:
  echo    pip install pycapcut pillow numpy opencv-python
  echo.
  pause
)
