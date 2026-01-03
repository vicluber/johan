@echo off
REM Windows Launcher for Steel Reinforcement Calculator
REM Double-click this file to run the calculator on Windows

python steel_calc.py
if errorlevel 1 (
    echo.
    echo Error: Python not found or script failed to run.
    echo Please make sure Python is installed.
    echo.
    pause
)
