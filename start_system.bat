@echo off
title Smart ATM Crime Detection & Prevention System
cls
echo ======================================================================
echo    STARTING SMART ATM CRIME DETECTION & PREVENTION SYSTEM
echo ======================================================================
echo.

cd /d "%~dp0"

echo Checking Python environment...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH! Please install Python 3.8+.
    pause
    exit /b 1
)

echo Starting Backend, AI Vision, and Web Security Operations Center...
python start_system.py

pause
