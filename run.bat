@echo off
echo ========================================
echo Starting WebPenetrator Pro...
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo [ERROR] Virtual environment not found!
    echo Please run install.bat first.
    pause
    exit /b 1
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Run the application
echo [+] Launching WebPenetrator Pro...
python main.py

REM If application crashes, keep window open
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Application crashed!
    echo Check the error messages above.
    pause
)
