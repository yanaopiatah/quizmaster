#!/usr/bin/env python3
"""
QuizMaster Setup Script
This script helps you set up the QuizMaster project environment.
"""

import subprocess
import sys
from pathlib import Path

def run_command(command, description):
    """Run a shell command and report status."""
    print(f"\n📦 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed!")
        print(f"Error: {e.stderr}")
        return False

def main():
    print("🎯 QuizMaster Setup")
    print("=" * 50)
    
    # Check Python version
    python_version = sys.version_info
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 10):
        print("❌ Python 3.10+ required!")
        sys.exit(1)
    print(f"✅ Python {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    # Check if virtual environment exists
    venv_path = Path("venv")
    if not venv_path.exists():
        print("\n📝 Creating virtual environment...")
        run_command(f"{sys.executable} -m venv venv", "Virtual environment creation")
    else:
        print("✅ Virtual environment already exists")
    
    # Install requirements
    pip_path = "venv/bin/pip" if not sys.platform.startswith('win') else "venv\\Scripts\\pip"
    run_command(f"{pip_path} install -r requirements.txt", "Installing dependencies")
    
    print("\n" + "=" * 50)
    print("🎉 Setup complete!")
    print("\nNext steps:")
    print("1. Activate virtual environment:")
    if sys.platform.startswith('win'):
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    print("\n2. Run the app:")
    print("   streamlit run Home.py")
    print("\n" + "=" * 50)

if __name__ == "__main__":
    main()
