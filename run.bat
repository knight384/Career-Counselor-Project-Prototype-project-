@echo off
REM Run the AI Career Counselor using the Python 3.13 virtual environment
REM (CrewAI requires Python >=3.10, <3.14 -- so we use venv313)

echo Starting AI Career Counselor...
"%~dp0venv313\Scripts\python.exe" "%~dp0main.py"
pause
