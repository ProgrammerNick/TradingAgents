#!/usr/bin/env python3
"""
Simple working test for GLM + TradingAgents
"""

import os
import sys
from pathlib import Path

# Add TradingAgents to Python path
trading_agents_path = Path(__file__).parent / "TradingAgents"
sys.path.insert(0, str(trading_agents_path))

def test_imports():
    """Test imports without Unicode issues"""
    print("Testing imports...")
    
    try:
        from tradingagents.default_config import DEFAULT_CONFIG
        print("DEFAULT_CONFIG imported successfully")
        return True
    except Exception as e:
        print(f"Failed to import DEFAULT_CONFIG: {e}")
        return False

def test_glm_provider():
    """Test GLM provider"""
    print("Testing GLM provider...")
    
    try:
        from dotenv import load_dotenv
        load_dotenv()  # Load environment variables
        
        from glm_provider import GLMProvider
        print("GLMProvider imported successfully")
        
        # Test configuration creation
        config = GLMProvider.create_glm_config("glm-4.6")
        print("GLM configuration created successfully")
        print(f"  - Provider: {config['llm_provider']}")
        print(f"  - Model: {config['deep_think_llm']}")
        print(f"  - Backend URL: {config['backend_url']}")
        
        return True
    except Exception as e:
        print(f"GLM provider test failed: {e}")
        return False

def main():
    """Run simple tests"""
    print("GLM + TradingAgents Simple Test")
    print("=" * 40)
    
    tests = [
        test_imports,
        test_glm_provider,
    ]
    
    passed = 0
    total = len(tests)
    
    for test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"Test failed with exception: {e}")
    
    print(f"\nResults: {passed}/{total} tests passed")
    
    if passed == total:
        print("\nSUCCESS: Basic setup is working!")
        print("\nNext steps:")
        print("1. Set GLM_API_KEY in .env file")
        print("2. Try running: python start_agents.py")
        print("3. Or try: streamlit run streamlit_trading_app.py")
    else:
        print("\nSome tests failed. Check the errors above.")
    
    return passed == total

if __name__ == "__main__":
    main()