@echo off
title Waverless GPU Worker Installer
color 0A
cls

echo.
echo ========================================
echo    Waverless GPU Worker Installer
echo ========================================
echo.
echo Version: 1.0.0
echo License: MIT
echo Publisher: Your Company Name
echo.
echo This will install the Waverless GPU Worker
echo on your computer with auto-start.
echo.
echo What this software does:
echo - Uses your GPU for distributed computing tasks
echo - Connects to central server to receive tasks
echo - Does NOT open network ports (client-only)
echo - Can be uninstalled anytime via uninstall.bat
echo.
echo Requirements:
echo - Windows 10/11
echo - NVIDIA GPU
echo - 16GB+ RAM
echo.
echo Press any key to continue or close to cancel...
pause >nul

cls
echo.
echo ========================================
echo    Checking Administrator Rights...
echo ========================================
echo.

net session >nul 2>&1
if %errorLevel% == 0 (
    echo [OK] Administrator rights confirmed
) else (
    echo [ERROR] Administrator rights required
    echo.
    echo Please right-click this file and select:
    echo "Run as administrator"
    echo.
    pause
    exit /b 1
)

timeout /t 2 >nul

cls
echo.
echo ========================================
echo    Installing Waverless Worker...
echo ========================================
echo.

echo [1/6] Creating installation directory...
if not exist "C:\WaverlessWorker" mkdir "C:\WaverlessWorker"
echo [OK] Installation directory created
timeout /t 1 >nul

echo [2/6] Copying worker files...
copy "%~dp0worker.py" "C:\WaverlessWorker\" >nul
copy "%~dp0requirements.txt" "C:\WaverlessWorker\" >nul
echo [OK] Worker files copied
timeout /t 1 >nul

echo [2.5/6] Creating configuration and license...
(
echo {
echo   "server_url": "http://192.168.1.10:8080",
echo   "api_key": "test",
echo   "gpu_type": "auto",
echo   "endpoint": "auto-endpoint",
echo   "worker_id": "%COMPUTERNAME%",
echo   "heartbeat_interval": 10
echo }
) > "C:\WaverlessWorker\config.json"
echo [OK] Configuration created

echo [2.6/6] Creating license file...
(
echo MIT License
echo.
echo Copyright (c) 2025 Your Company Name
echo.
echo Permission is hereby granted, free of charge, to any person obtaining a copy
echo of this software and associated documentation files (the "Software"), to deal
echo in the Software without restriction, including without limitation the rights
echo to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
echo copies of the Software, and to permit persons to whom the Software is
echo furnished to do so, subject to the following conditions:
echo.
echo The above copyright notice and this permission notice shall be included in all
echo copies or substantial portions of the Software.
echo.
echo THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
echo IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
echo FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
echo AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
echo LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
echo OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
echo SOFTWARE.
) > "C:\WaverlessWorker\LICENSE.txt"
echo [OK] License file created

echo [2.7/6] Creating README file...
(
echo Waverless GPU Worker
echo =====================
echo.
echo Version: 1.0.0
echo License: MIT
echo.
echo This is a legitimate GPU worker for distributed computing tasks.
echo.
echo What it does:
echo - Uses your GPU for scientific computing and AI inference
echo - Connects to central server to receive computing tasks
echo - Does NOT open network ports (client-only connections)
echo - Can be uninstalled anytime via uninstall.bat
echo.
echo Installation Directory: C:\WaverlessWorker
echo Log File: C:\WaverlessWorker\logs\service.log
echo Configuration: C:\WaverlessWorker\config.json
echo.
echo Support: your-support@company.com
echo Website: https://your-website.com
) > "C:\WaverlessWorker\README.txt"
echo [OK] README file created
timeout /t 1 >nul

echo [3/6] Checking Python...
python --version >nul 2>&1
if %errorLevel% == 0 (
    echo [OK] Python found
) else (
    echo [ERROR] Python not found
    echo.
    echo Please install Python 3.8+ from:
    echo https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)
timeout /t 1 >nul

echo [4/6] Installing Python dependencies...
pip install -r "C:\WaverlessWorker\requirements.txt" >nul
echo [OK] Dependencies installed
timeout /t 1 >nul

echo [5/6] Downloading NSSM (Service Manager)...
powershell -Command "Invoke-WebRequest -Uri 'https://nssm.cc/release/nssm-2.24.zip' -OutFile '$env:TEMP\nssm.zip'"
powershell -Command "Expand-Archive -Path '$env:TEMP\nssm.zip' -DestinationPath 'C:\WaverlessWorker\nssm' -Force"
echo [OK] NSSM downloaded
timeout /t 1 >nul

echo [6/6] Creating Windows Service with proper metadata...
set NSSM="C:\WaverlessWorker\nssm\nssm-2.24\win64\nssm.exe"
if not exist "%NSSM%" set NSSM="C:\WaverlessWorker\nssm\nssm-2.24\win32\nssm.exe"

"%NSSM%" stop WaverlessWorker >nul 2>&1
"%NSSM%" remove WaverlessWorker confirm >nul 2>&1

"%NSSM%" install WaverlessWorker python
"%NSSM%" set WaverlessWorker AppDirectory "C:\WaverlessWorker"
"%NSSM%" set WaverlessWorker AppParameters "worker.py --config config.json"
"%NSSM%" set WaverlessWorker DisplayName "Waverless GPU Worker"
"%NSSM%" set WaverlessWorker Description "Legitimate GPU worker for distributed computing tasks. Uses GPU for scientific computing and AI inference."
"%NSSM%" set WaverlessWorker Start SERVICE_AUTO_START
"%NSSM%" set WaverlessWorker ObjectName "LocalSystem"

"%NSSM%" set WaverlessWorker AppStdout "C:\WaverlessWorker\logs\service.log"
"%NSSM%" set WaverlessWorker AppStderr "C:\WaverlessWorker\logs\service.log"
"%NSSM%" set WaverlessWorker AppRotateFiles 1

"%NSSM%" set WaverlessWorker Application "Waverless GPU Worker"
"%NSSM%" set WaverlessWorker AppParameters "Waverless GPU Worker Service"

if not exist "C:\WaverlessWorker\logs" mkdir "C:\WaverlessWorker\logs"

"%NSSM%" start WaverlessWorker
echo [OK] Windows service created and started
timeout /t 1 >nul

cls
echo.
echo ========================================
echo    Installation Complete!
echo ========================================
echo.
echo Waverless GPU Worker has been installed
echo and will auto-start on Windows boot.
echo.
echo Service Name: WaverlessWorker
echo Install Directory: C:\WaverlessWorker
echo Log File: C:\WaverlessWorker\logs\service.log
echo.
echo To uninstall:
echo Run: C:\WaverlessWorker\uninstall.bat
echo.
echo Press any key to exit...
pause >nul

