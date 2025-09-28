import os
import subprocess
import sys

def install_requirements():
    """Install required packages"""
    print("Installing requirements...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    print("Requirements installed successfully!")

def build_executables():
    """Build executable files for both applications"""
    print("Building executables...")
    
    # Build main OLX Marketing Tool
    print("Building OLX Marketing Tool...")
    subprocess.run([
        "pyinstaller",
        "--onefile",
        "--windowed",
        "--name=OLX_Marketing_Tool",
        "--icon=icon.ico" if os.path.exists("icon.ico") else "",
        "olx_marketing_tool.py"
    ], check=True)
    
    # Build Key Generator
    print("Building Key Generator...")
    subprocess.run([
        "pyinstaller",
        "--onefile",
        "--windowed",
        "--name=Key_Generator",
        "--icon=icon.ico" if os.path.exists("icon.ico") else "",
        "key_generator.py"
    ], check=True)
    
    print("Executables built successfully!")

def create_installer_script():
    """Create a simple installer script"""
    installer_content = '''@echo off
echo OLX Marketing Tool - Installation Script
echo ======================================
echo.
echo This will install the OLX Marketing Tool and Key Generator
echo.
pause
echo.
echo Installing files...
if not exist "C:\\Program Files\\OLX Marketing Tool" mkdir "C:\\Program Files\\OLX Marketing Tool"
copy "OLX_Marketing_Tool.exe" "C:\\Program Files\\OLX Marketing Tool\\"
copy "Key_Generator.exe" "C:\\Program Files\\OLX Marketing Tool\\"
echo.
echo Installation completed!
echo.
echo You can now run the software from:
echo C:\\Program Files\\OLX Marketing Tool\\
echo.
pause
'''
    
    with open("install.bat", "w") as f:
        f.write(installer_content)
    
    print("Installer script created!")

def main():
    print("OLX Marketing Tool - Build Script")
    print("=================================")
    print()
    
    try:
        # Install requirements
        install_requirements()
        print()
        
        # Build executables
        build_executables()
        print()
        
        # Create installer
        create_installer_script()
        print()
        
        print("Build completed successfully!")
        print("Executables are in the 'dist' folder")
        print("Run 'install.bat' to install the software")
        
    except Exception as e:
        print(f"Build failed: {str(e)}")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())