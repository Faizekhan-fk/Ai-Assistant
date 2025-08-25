@echo off
echo ========================================
echo Starting Advanced AI Assistant...
echo ========================================

if not exist "venv" (
    echo ERROR: Virtual environment not found!
    echo Please run install.bat first
    pause
    exit /b 1
)

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Starting AI Assistant...
python main.py

echo.
echo AI Assistant has stopped.
pause
