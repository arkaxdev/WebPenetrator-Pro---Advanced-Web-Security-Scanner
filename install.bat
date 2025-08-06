@echo off
echo ========================================
echo WebPenetrator Pro Installation Script
echo ========================================
echo.

REM Check Python installation
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH!
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

echo [+] Python is installed
echo.

REM Create virtual environment
echo [+] Creating virtual environment...
python -m venv venv
if %errorlevel% neq 0 (
    echo [ERROR] Failed to create virtual environment!
    pause
    exit /b 1
)

echo [+] Virtual environment created
echo.

REM Activate virtual environment
echo [+] Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo [+] Upgrading pip...
python -m pip install --upgrade pip

REM Install requirements
echo [+] Installing requirements...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install requirements!
    echo Please check the error messages above.
    pause
    exit /b 1
)

echo.
echo ========================================
echo Installation completed successfully!
echo ========================================
echo.
echo To run WebPenetrator Pro:
echo 1. Run: venv\Scripts\activate.bat
echo 2. Run: python main.py
echo.
echo Or simply run: run.bat
echo.
pause
