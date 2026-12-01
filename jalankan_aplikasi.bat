@echo off
cd /d "%~dp0"
python -m pip install "requests>=2.31,<3"
if errorlevel 1 goto gagal
python main.py
if errorlevel 1 goto gagal
exit /b 0
:gagal
echo.
echo Terjadi kesalahan. Baca pesan di atas.
pause
