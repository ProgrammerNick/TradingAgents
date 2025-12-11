#!/usr/bin/env python3
"""
Script to start TradingAgents using Python packages
"""

import os
import sys
from pathlib import Path

# Add TradingAgents to Python path
trading_agents_path = Path(__file__).parent / "TradingAgents"
sys.path.insert(0, str(trading_agents_path))

from tradingagents.graph.trading_graph import TradingAgentsGraph
from tradingagents.default_config import DEFAULT_CONFIG
from glm_provider import GLMProvider
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


def create_glm_config(api_key: str, model_name: str = "glm-4.6"):
    """Create configuration for GLM integration"""
    config = DEFAULT_CONFIG.copy()
    
    # Update LLM configuration for GLM
    config.update({
        "llm_provider": "openai",  # Use OpenAI interface for compatibility
        "deep_think_llm": model_name,
        "quick_think_llm": model_name,
        "backend_url": "https://api.z.ai/api/paas/v4",
        "glm_api_key": api_key,
        "max_recur_limit": 500,  # Increase recursion limit
    })
    
    # Set environment variable for OpenAI client
    os.environ["OPENAI_API_KEY"] = api_key
    
    return config


def start_agents_with_glm(api_key: str, ticker: str = "NVDA", date: str = "2024-05-10", model_name: str = "glm-4.6"):
    """
    Start TradingAgents with GLM integration
    
    Args:
        api_key: GLM API key
        ticker: Stock ticker symbol
        date: Trading date
        model_name: GLM model name
    """
    print(f"🚀 Starting TradingAgents with GLM {model_name}")
    print(f"📈 Analyzing {ticker} for date {date}")
    print("=" * 50)
    
    # Create GLM provider instance
    glm_provider = GLMProvider(api_key, model_name)
    
    # Create GLM configuration
    config = create_glm_config(api_key, model_name)
    
    # Initialize TradingAgents with GLM config
    ta = TradingAgentsGraph(debug=True, config=config)
    
    try:
        # Run the analysis
        final_state, decision = ta.propagate(ticker, date)
        
        print("\n" + "=" * 50)
        print("📊 TRADING DECISION")
        print("=" * 50)
        print(decision)
        
        # Print detailed reports
        if hasattr(final_state, 'get'):
            print("\n📋 DETAILED REPORTS:")
            print("-" * 30)
            
            if 'market_report' in final_state:
                print(f"📈 Market Analysis:\n{final_state['market_report']}\n")
            
            if 'sentiment_report' in final_state:
                print(f"💭 Sentiment Analysis:\n{final_state['sentiment_report']}\n")
            
            if 'news_report' in final_state:
                print(f"📰 News Analysis:\n{final_state['news_report']}\n")
            
            if 'fundamentals_report' in final_state:
                print(f"💰 Fundamentals Analysis:\n{final_state['fundamentals_report']}\n")
        
        return final_state, decision
        
    except Exception as e:
        print(f"❌ Error running TradingAgents: {str(e)}")
        return None, None


def main():
    """Main function to run the agents"""
    # Get API key from environment or prompt user
    api_key = os.getenv("GLM_API_KEY")
    if not api_key:
        api_key = input("Please enter your GLM API key: ").strip()
    
    if not api_key:
        print("❌ GLM API key is required!")
        return
    
    # Get user inputs
    ticker = input("Enter stock ticker (default: NVDA): ").strip() or "NVDA"
    date = input("Enter date (default: 2024-05-10): ").strip() or "2024-05-10"
    model_name = input("Enter GLM model (default: glm-4.6): ").strip() or "glm-4.6"
    
    # Start agents
    start_agents_with_glm(api_key, ticker, date, model_name)


if __name__ == "__main__":
    main()