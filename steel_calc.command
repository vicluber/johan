#!/bin/bash
# macOS Launcher for Steel Reinforcement Calculator
# Double-click this file to run the calculator on macOS

# Change to the directory where this script is located
cd "$(dirname "$0")"

# Run the Python script
python3 steel_calc.py

# Keep terminal open if there's an error
if [ $? -ne 0 ]; then
    echo ""
    echo "Error: Python not found or script failed to run."
    echo "Press Enter to exit..."
    read
fi
