#!/bin/bash
# COVID-19 Visualization Project Setup Script for Linux/Mac
# This script installs dependencies and runs the project

echo "========================================"
echo "COVID-19 Visualization Setup"
echo "========================================"
echo

echo "Checking Python installation..."
python3 --version
if [ $? -ne 0 ]; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8 or higher"
    exit 1
fi
echo

echo "Installing required packages..."
pip3 install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
echo

echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo
echo "To run the project, use one of these commands:"
echo "  python3 main.py              - Interactive menu"
echo "  python3 matplotlib_animation.py - Matplotlib version"
echo "  python3 plotly_animation.py  - Plotly version"
echo "  python3 simple_example.py    - Simple static chart"
echo

