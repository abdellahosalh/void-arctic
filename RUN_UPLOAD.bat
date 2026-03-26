@echo off
title Void Arctic - Printify Bulk Uploader
color 0A
echo.
echo  ================================================
echo    VOID ARCTIC - Printify Bulk Upload Tool
echo  ================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo  [ERROR] Python is not installed!
    echo.
    echo  Please install Python from: https://www.python.org/downloads/
    echo  Make sure to check "Add Python to PATH" during install.
    echo.
    pause
    exit
)

echo  [1/3] Python found. Installing required packages...
pip install requests pillow --quiet
echo  [2/3] Packages ready.
echo.
echo  [3/3] Starting bulk upload...
echo.
echo  ------------------------------------------------
python upload_to_printify.py
echo  ------------------------------------------------
echo.
echo  Done! Check your Printify dashboard.
echo.
pause
