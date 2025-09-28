#!/bin/bash

echo "OLX Marketing Tool - Linux/Mac Build Script"
echo "==========================================="
echo

echo "Installing Python packages..."
pip3 install requests beautifulsoup4 Pillow pyinstaller

echo
echo "Building executables..."
python3 build_simple.py

echo
echo "Build completed!"
echo "Check the 'dist' folder for your executables."
echo