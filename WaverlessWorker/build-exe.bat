@echo off
echo === Building Waverless Worker Single-File EXE ===
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found. Please install Python 3.8+
    echo Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Install PyInstaller
echo Installing PyInstaller...
pip install pyinstaller

REM Install dependencies
echo Installing dependencies...
pip install requests

REM Build single-file EXE with PyInstaller
echo Building single-file EXE...
pyinstaller --onefile --name WaverlessWorker --clean --noconfirm worker.py

if errorlevel 1 (
    echo ERROR: Build failed
    pause
    exit /b 1
)

echo.
echo === Build Complete ===
echo EXE location: dist\WaverlessWorker.exe
echo.
echo This is a single-file executable that includes everything needed.
echo.
pause
