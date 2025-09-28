@echo off
echo OLX Marketing Tool - Windows Build Script
echo ========================================
echo.

echo Installing Python packages...
pip install requests beautifulsoup4 Pillow pyinstaller

echo.
echo Building executables...
python build_simple.py

echo.
echo Build completed!
echo Check the 'dist' folder for your executables.
echo.
pause