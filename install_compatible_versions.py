#!/usr/bin/env python3
"""
Install compatible versions for TradingAgents
"""

import subprocess
import sys

def run_command(command):
    """Run a command and return the result"""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        print(f"Command: {command}")
        print(f"Exit code: {result.returncode}")
        if result.stdout:
            print(f"Output: {result.stdout}")
        if result.stderr:
            print(f"Error: {result.stderr}")
        return result.returncode == 0
    except Exception as e:
        print(f"Failed to run command {command}: {e}")
        return False

def main():
    """Main function to install compatible versions"""
    print("Installing compatible versions for TradingAgents...")
    print("=" * 50)
    
    # Uninstall conflicting packages first
    print("Uninstalling conflicting packages...")
    packages_to_uninstall = [
        "langchain", "langchain-openai", "langchain-experimental", 
        "langgraph", "langchain-core", "numpy"
    ]
    
    for package in packages_to_uninstall:
        run_command(f"python -m pip uninstall {package} -y")
    
    # Install compatible versions
    packages_to_install = [
        "numpy==1.26.4",
        "langchain==0.1.0",
        "langchain-openai==0.0.2", 
        "langchain-experimental==0.0.40",
        "langgraph==0.0.20",
        "langchain-core==0.1.7"
    ]
    
    print("Installing compatible versions...")
    for package in packages_to_install:
        if not run_command(f"python -m pip install {package}"):
            print(f"Failed to install {package}")
            return False
    
    print("\nInstallation completed!")
    print("\nNext steps:")
    print("1. Run: python run_test.py")
    print("2. If tests pass, try: python start_agents.py")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)