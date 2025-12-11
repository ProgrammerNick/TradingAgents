#!/usr/bin/env python3
"""
Script to fix langchain/langgraph version compatibility issues (v3)
Uses versions compatible with numpy 2.x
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
    """Main function to fix dependencies"""
    print("Fixing langchain/langgraph dependency issues...")
    print("=" * 50)
    
    # Install versions compatible with numpy 2.x
    packages_to_install = [
        "langchain>=0.3.0",
        "langchain-openai>=0.2.0", 
        "langchain-experimental>=0.3.0",
        "langgraph>=0.2.0",
        "langchain-core>=0.3.0"
    ]
    
    print("Installing compatible versions for numpy 2.x...")
    for package in packages_to_install:
        if not run_command(f"python -m pip install {package}"):
            print(f"Failed to install {package}")
            return False
    
    print("\nDependency fix completed!")
    print("\nNext steps:")
    print("1. Run: python run_test.py")
    print("2. If tests pass, try: python start_agents.py")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)