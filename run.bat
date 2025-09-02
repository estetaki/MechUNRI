@echo off
REM MechLab run.bat — safer runner for Windows
REM Usage: double-click or run from project folder

SETLOCAL
REM ensure working directory is the script folder
cd /d "%~dp0"

REM try to activate a virtualenv if present
if exist ".venv\Scripts\activate.bat" (
  echo Activating virtualenv...
  call .venv\Scripts\activate.bat
) else (
  echo No virtualenv found at .venv — continuing with system Python.
)

REM check python availability
python --version >nul 2>&1
if errorlevel 1 (
  echo Python not found. Make sure Python is installed and added to PATH.
  echo Visit https://www.python.org/downloads/
  pause
  goto :eof
)

echo Starting MechLab (Streamlit)...
REM Prefer using the python -m streamlit entry so 'streamlit' does not need to be on PATH
python -m streamlit run app.py

pause
