@echo off
echo ========================================
echo English Speaking Evaluation Assistant
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed!
    echo.
    echo Please install Python from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo Python detected!
python --version
echo.

REM Check if packages are installed
echo Checking packages...
python -c "import streamlit" >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo ERROR: Required packages not installed!
    echo.
    echo Installing packages now...
    echo.
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo.
        echo ERROR: Failed to install packages!
        pause
        exit /b 1
    )
)

echo.
echo Starting application...
echo.
echo The application will open in your browser at:
echo http://localhost:8501
echo.
echo Press Ctrl+C to stop the server
echo.

streamlit run app.py

pause
