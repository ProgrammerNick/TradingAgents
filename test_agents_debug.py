#!/usr/bin/env python3
"""
Simple test script to run agents with debug output
"""

import os
import sys
from pathlib import Path

# Add TradingAgents to Python path
trading_agents_path = Path(__file__).parent / "TradingAgents"
sys.path.insert(0, str(trading_agents_path))

from tradingagents.graph.trading_graph import TradingAgentsGraph
from tradingagents.default_config import DEFAULT_CONFIG
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_agents():
    """Test agents with debug output"""
    
    # Get API key
    api_key = os.getenv("GLM_API_KEY")
    if not api_key:
        print("GLM_API_KEY not found in environment variables")
        return False
    
    # Create configuration
    config = DEFAULT_CONFIG.copy()
    config.update({
        "llm_provider": "openai",
        "deep_think_llm": "glm-4.6",
        "quick_think_llm": "glm-4.6",
        "backend_url": "https://api.z.ai/api/paas/v4",
        "glm_api_key": api_key,
        "max_recur_limit": 500,
    })
    
    print("Starting TradingAgents test...")
    print(f"Model: {config['deep_think_llm']}")
    print(f"Backend: {config['backend_url']}")
    print("=" * 50)
    
    try:
        # Initialize TradingAgents
        ta = TradingAgentsGraph(debug=True, config=config)
        
        # Run analysis with a simple case
        print("Running analysis...")
        final_state, decision = ta.propagate("AAPL", "2024-01-15")
        
        print("\nAnalysis completed successfully!")
        print(f"Decision: {decision}")
        return True
        
    except Exception as e:
        print(f"Error occurred: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_agents()