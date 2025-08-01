#!/bin/bash

# MeshStructGen Python Version Installation Script

echo "MeshStructGen Python Version - Installation Script"
echo "=================================================="

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed. Please install Python 3.6+ first."
    exit 1
fi

# Check Python version
python_version=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
echo "Found Python version: $python_version"

# Check if pip is available
if ! command -v pip3 &> /dev/null; then
    echo "Error: pip3 is not installed. Please install pip3 first."
    exit 1
fi

# Install dependencies
echo "Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully!"
else
    echo "❌ Failed to install dependencies. Please check your pip installation."
    exit 1
fi

# Test the installation
echo "Testing installation..."
python3 -c "import numpy; print('✅ NumPy imported successfully')"

if [ $? -eq 0 ]; then
    echo ""
    echo "🎉 Installation completed successfully!"
    echo ""
    echo "To use MeshStructGen:"
    echo "1. Place your Triangle mesh files in the Triangle_Files/ directory"
    echo "2. Run: python3 main.py"
    echo "3. Check the generated output directory"
    echo ""
    echo "For more information, see README.md"
else
    echo "❌ Installation test failed. Please check your Python environment."
    exit 1
fi 