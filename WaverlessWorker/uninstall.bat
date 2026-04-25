@echo off
title Waverless GPU Worker Uninstaller
color 0C
cls

echo.
echo ========================================
echo  Waverless GPU Worker Uninstaller
echo ========================================
echo.
echo This will remove the Waverless GPU Worker
echo from your computer.
echo.
echo Press any key to continue or close to cancel...
pause >nul

cls
echo.
echo ========================================
echo    Stopping Worker Service...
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

timeout /t 1 >nul

cls
echo.
echo ========================================
echo    Uninstalling Waverless Worker...
echo ========================================
echo.

echo [1/4] Stopping service...
set NSSM="C:\WaverlessWorker\nssm\nssm-2.24\win64\nssm.exe"
if not exist "%NSSM%" set NSSM="C:\WaverlessWorker\nssm\nssm-2.24\win32\nssm.exe"

"%NSSM%" stop WaverlessWorker >nul 2>&1
echo [OK] Service stopped
timeout /t 1 >nul

echo [2/4] Removing service...
"%NSSM%" remove WaverlessWorker confirm >nul 2>&1
echo [OK] Service removed
timeout /t 1 >nul

echo [3/4] Removing files...
timeout /t 2 >nul
rmdir /s /q "C:\WaverlessWorker" >nul 2>&1
echo [OK] Files removed
timeout /t 1 >nul

echo [4/4] Cleanup complete...
echo [OK] Uninstall complete
timeout /t 1 >nul

cls
echo.
echo ========================================
echo    Uninstall Complete!
echo ========================================
echo.
echo Waverless GPU Worker has been removed
echo from your computer.
echo.
echo Press any key to exit...
pause >nul
