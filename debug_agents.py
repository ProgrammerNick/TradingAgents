#!/usr/bin/env python3
"""
Debug script to check agent workflow and identify issues
"""

import os
import sys
from pathlib import Path

# Add TradingAgents to Python path
trading_agents_path = Path(__file__).parent / "TradingAgents"
sys.path.insert(0, str(trading_agents_path))

from dotenv import load_dotenv
load_dotenv()

def debug_agent_workflow():
    """Debug agent workflow to identify issues"""
    print("Debugging TradingAgents workflow...")
    print("=" * 50)
    
    try:
        from tradingagents.graph.trading_graph import TradingAgentsGraph
        from tradingagents.default_config import DEFAULT_CONFIG
        from glm_provider import GLMProvider
        
        # Create minimal test config
        config = DEFAULT_CONFIG.copy()
        api_key = os.getenv("GLM_API_KEY")
        if not api_key:
            print("❌ GLM_API_KEY not found in environment!")
            return False
            
        config.update({
            "llm_provider": "openai",
            "deep_think_llm": "glm-4.6",
            "quick_think_llm": "glm-4.6",
            "backend_url": "https://open.bigmodel.cn/api/paas/v4/",
            "glm_api_key": api_key,
            "max_recur_limit": 20,  # Lower limit for debugging
        })
        
        # Set environment variable for OpenAI client
        os.environ["OPENAI_API_KEY"] = api_key
        
        print("Initializing TradingAgents with debug config...")
        ta = TradingAgentsGraph(debug=True, config=config)
        
        print("Testing single agent call...")
        
        # Test individual components
        try:
            from tradingagents.agents.analysts.market_analyst import create_market_analyst
            market_analyst = create_market_analyst(ta.quick_thinking_llm)
            print("Market analyst created")
        except Exception as e:
            print(f"❌ Market analyst failed: {e}")
            
        # Test tool execution
        try:
            from tradingagents.agents.utils.core_stock_tools import get_stock_data
            print("Stock data tools available")
        except Exception as e:
            print(f"❌ Stock tools failed: {e}")
            
        print("\nTesting basic state propagation...")
        
        # Create minimal test state
        test_state = {
            "company_of_interest": "AAPL",
            "trade_date": "2024-01-01",
            "messages": [],
        }
        
        # Test single step
        try:
            result = ta.graph.invoke(test_state)
            print("Single step successful")
            print(f"Result keys: {list(result.keys())}")
        except Exception as e:
            print(f"❌ Step failed: {e}")
            import traceback
            traceback.print_exc()
            
        return True
        
    except Exception as e:
        print(f"Debug failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = debug_agent_workflow()
    if success:
        print("\n✅ Debug completed successfully!")
    else:
        print("\n❌ Debug failed!")