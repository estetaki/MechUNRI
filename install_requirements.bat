@echo off
REM install_requirements.bat — create virtualenv and install Python deps for MechLab
REM Usage: double-click or run from project folder in Command Prompt (not PowerShell)

SETLOCAL
cd /d "%~dp0"

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
  echo Python not found. Please install Python and ensure it's in PATH.
  echo Download: https://www.python.org/downloads/
  pause
  goto :eof
)

REM Create virtualenv if not exists
if exist ".venv\Scripts\activate.bat" (
  echo Virtual environment already exists at .venv
) else (
  echo Creating virtual environment...
  python -m venv .venv
  if errorlevel 1 (
    echo Failed to create virtual environment.
    pause
    goto :eof
  )
)

echo Activating virtualenv...
call .venv\Scripts\activate.bat

echo Upgrading pip...
python -m pip install --upgrade pip

echo Installing packages from requirements.txt...
pip install -r requirements.txt

echo.
echo Installation complete.
echo To run the app: python -m streamlit run app.py
pause
