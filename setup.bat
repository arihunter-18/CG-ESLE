@echo off
REM COVID-19 Visualization Project Setup Script for Windows
REM This script installs dependencies and runs the project

echo ========================================
echo COVID-19 Visualization Setup
echo ========================================
echo.

echo Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)
echo.

echo Installing required packages...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To run the project, use one of these commands:
echo   python main.py              - Interactive menu
echo   python matplotlib_animation.py - Matplotlib version
echo   python plotly_animation.py  - Plotly version
echo   python simple_example.py    - Simple static chart
echo.

pause

