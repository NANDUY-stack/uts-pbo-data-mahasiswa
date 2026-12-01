@echo off
cd /d "%~dp0"
python -m pip install "requests>=2.31,<3" pyinstaller
if errorlevel 1 goto gagal
python -m PyInstaller --onefile --noconsole --clean --name app_mahasiswa main.py
if errorlevel 1 goto gagal
echo.
echo Berhasil: dist\app_mahasiswa.exe
pause
exit /b 0
:gagal
echo.
echo Build gagal. Baca pesan di atas.
pause
