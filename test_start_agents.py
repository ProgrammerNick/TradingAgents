#!/usr/bin/env python3
"""
Test script for start_agents.py with default values
"""

import os
import sys
from pathlib import Path

# Add TradingAgents to Python path
trading_agents_path = Path(__file__).parent / "TradingAgents"
sys.path.insert(0, str(trading_agents_path))

from dotenv import load_dotenv
load_dotenv()

def test_start_agents():
    """Test start_agents.py with default values"""
    print("Testing start_agents.py with default values...")
    print("=" * 50)
    
    try:
        from start_agents import start_agents_with_glm
        
        # Use default values
        api_key = os.getenv("GLM_API_KEY")
        ticker = "AAPL"
        date = "2024-01-15"
        model_name = "glm-4.6"
        
        print(f"Using API key: {'*' * 8}{'*' * 8}")
        print(f"Ticker: {ticker}")
        print(f"Date: {date}")
        print(f"Model: {model_name}")
        print()
        
        # Run with default values
        final_state, decision = start_agents_with_glm(api_key, ticker, date, model_name)
        
        print("\n" + "=" * 50)
        print("✅ SUCCESS: TradingAgents completed!")
        print(f"Decision: {decision}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_start_agents()
    sys.exit(0 if success else 1)