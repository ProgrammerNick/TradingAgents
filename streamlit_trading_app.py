#!/usr/bin/env python3
"""
Streamlit App for TradingAgents with GLM Integration
"""

import os
import sys
import streamlit as st
from pathlib import Path
from datetime import datetime, timedelta
import pandas as pd
import json

# Add TradingAgents to Python path
trading_agents_path = Path(__file__).parent / "TradingAgents"
sys.path.insert(0, str(trading_agents_path))

from tradingagents.graph.trading_graph import TradingAgentsGraph
from tradingagents.default_config import DEFAULT_CONFIG
from glm_provider import GLMProvider
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="TradingAgents with GLM",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
    .agent-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .decision-box {
        background-color: #e8f4f8;
        border-left: 5px solid #1f77b4;
        padding: 1rem;
        margin: 1rem 0;
    }
    .success {
        color: #2e8b57;
        font-weight: bold;
    }
    .warning {
        color: #ff8c00;
        font-weight: bold;
    }
    .error {
        color: #dc143c;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)


def create_glm_config(gemini_api_key: str, api_key: str, model_name: str = "glm-4.6"):
    """Create configuration for GLM integration"""
    config = DEFAULT_CONFIG.copy()
    
    # Update LLM configuration for GLM
    config.update({
        "llm_provider": "openai",  # Use OpenAI interface for compatibility
        "deep_think_llm": model_name,
        "quick_think_llm": model_name,
        "backend_url": "https://api.z.ai/api/paas/v4",
        "glm_api_key": api_key,
        "gemini_api_key": gemini_api_key
    })
    
    # Set environment variable for OpenAI client
    os.environ["OPENAI_API_KEY"] = api_key
    
    return config


def run_trading_analysis(gemini_api_key: str, api_key: str, ticker: str, date: str, model_name: str = "glm-4.6"):
    """
    Run TradingAgents analysis with GLM
    
    Args:
        gemini_api_key: Gemini Api Key
        api_key: GLM API key
        ticker: Stock ticker symbol
        date: Trading date
        model_name: GLM model name
        
    Returns:
        Tuple of (final_state, decision)
    """
    try:
        # Create GLM configuration
        config = create_glm_config(gemini_api_key, api_key, model_name)
        
        # Initialize TradingAgents with GLM config
        ta = TradingAgentsGraph(debug=False, config=config)
        
        # Run the analysis
        final_state, decision = ta.propagate(ticker, date)
        
        return final_state, decision
        
    except Exception as e:
        st.error(f"Error running analysis: {str(e)}")
        return None, None


def display_fundamentals_and_news(final_state):
    """Display fundamentals and news reports"""
    if not final_state:
        return
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 💰 Fundamentals Analysis")
        if 'fundamentals_report' in final_state:
            st.markdown(f"<div class='agent-card'>{final_state['fundamentals_report']}</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("### 📰 News Analysis")
        if 'news_report' in final_state:
            st.markdown(f"<div class='agent-card'>{final_state['news_report']}</div>", unsafe_allow_html=True)


def display_agent_reports(final_state):
    """Display detailed reports from each agent"""
    if not final_state:
        return
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📈 Market Analysis")
        if 'market_report' in final_state:
            st.markdown(f"<div class='agent-card'>{final_state['market_report']}</div>", unsafe_allow_html=True)
        
        st.markdown("### 💭 Sentiment Analysis")
        if 'sentiment_report' in final_state:
            st.markdown(f"<div class='agent-card'>{final_state['sentiment_report']}</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("### 📰 News Analysis")
        if 'news_report' in final_state:
            st.markdown(f"<div class='agent-card'>{final_state['news_report']}</div>", unsafe_allow_html=True)
        
        st.markdown("### 💰 Fundamentals Analysis")
        if 'fundamentals_report' in final_state:
            st.markdown(f"<div class='agent-card'>{final_state['fundamentals_report']}</div>", unsafe_allow_html=True)


def display_investment_debate(final_state):
    """Display investment debate details"""
    if not final_state or 'investment_debate_state' not in final_state:
        return
    
    debate_state = final_state['investment_debate_state']
    
    st.markdown("### 🤔 Investment Debate")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 🐂 Bull Researcher")
        if 'bull_history' in debate_state and debate_state['bull_history']:
            # Split the history string into individual arguments
            bull_args = [arg.strip() for arg in debate_state['bull_history'].split('\n') if arg.strip()]
            # Show last 2 arguments
            for i, bull_arg in enumerate(bull_args[-2:], 1):
                st.markdown(f"**Argument {i}:** {bull_arg}")
    
    with col2:
        st.markdown("#### 🐻 Bear Researcher")
        if 'bear_history' in debate_state and debate_state['bear_history']:
            # Split the history string into individual arguments
            bear_args = [arg.strip() for arg in debate_state['bear_history'].split('\n') if arg.strip()]
            # Show last 2 arguments
            for i, bear_arg in enumerate(bear_args[-2:], 1):
                st.markdown(f"**Argument {i}:** {bear_arg}")
    
    if 'judge_decision' in debate_state:
        st.markdown("#### ⚖️ Judge Decision")
        st.markdown(f"<div class='decision-box'>{debate_state['judge_decision']}</div>", unsafe_allow_html=True)


def display_risk_analysis(final_state):
    """Display risk management analysis"""
    if not final_state or 'risk_debate_state' not in final_state:
        return
    
    risk_state = final_state['risk_debate_state']
    
    st.markdown("### ⚠️ Risk Management")
    
    if 'judge_decision' in risk_state:
        st.markdown("#### 🛡️ Risk Manager Decision")
        st.markdown(f"<div class='decision-box'>{risk_state['judge_decision']}</div>", unsafe_allow_html=True)


def main():
    """Main Streamlit application"""
    # Header
    st.markdown('<h1 class="main-header">📈 TradingAgents with GLM Integration</h1>', unsafe_allow_html=True)
    
    # Sidebar for configuration
    st.sidebar.markdown("## ⚙️ Configuration")
    
    # API Key input
    api_key = st.sidebar.text_input(
        "GLM API Key",
        type="password",
        value=os.getenv("GLM_API_KEY", ""),
        help="Enter your GLM API key from BigModel"
    )

        # API Key input
    gemini_api_key = st.sidebar.text_input(
        "Gemini API Key",
        type="password",
        value=os.getenv("GEMINI_API_KEY", ""),
        help="Enter your Gemini API Key"
    )
    
    # Model selection
    model_options = ["glm-4.6", "glm-4", "glm-3-turbo"]
    selected_model = st.sidebar.selectbox(
        "GLM Model",
        model_options,
        index=0,
        help="Select GLM model to use"
    )
    
    # Stock ticker input
    ticker = st.sidebar.text_input(
        "Stock Ticker",
        value="NVDA",
        help="Enter stock ticker symbol (e.g., NVDA, AAPL, TSLA)"
    ).upper()
    
    # Date selection
    default_date = datetime.now() - timedelta(days=1)
    selected_date = st.sidebar.date_input(
        "Analysis Date",
        value=default_date,
        max_value=datetime.now() - timedelta(days=1),
        help="Select date for analysis"
    )
    
    date_str = selected_date.strftime("%Y-%m-%d")
    
    # Advanced settings
    with st.sidebar.expander("Advanced Settings"):
        max_debate_rounds = st.slider(
            "Max Debate Rounds",
            min_value=1,
            max_value=5,
            value=1,
            help="Number of debate rounds between researchers"
        )
        
        debug_mode = st.checkbox(
            "Debug Mode",
            value=False,
            help="Enable detailed logging"
        )
    
    # Main content area
    if not api_key:
        st.warning("⚠️ Please enter your GLM API key in the sidebar to continue.")
        st.markdown("""
        ### How to get GLM API Key:
        1. Visit [BigModel](https://bigmodel.cn/)
        2. Create an account and verify your identity
        3. Navigate to API Keys section
        4. Generate a new API key
        5. Copy and paste it in the sidebar
        """)
        return
    
    # Run analysis button
    if st.button("🚀 Run Trading Analysis", type="primary", use_container_width=True):
        with st.spinner(f"Analyzing {ticker} with GLM {selected_model}..."):
            # Update config with advanced settings
            config = create_glm_config(gemini_api_key, api_key, selected_model)
            config["max_debate_rounds"] = max_debate_rounds
            
            # Run analysis
            final_state, decision = run_trading_analysis(gemini_api_key, api_key, ticker, date_str, selected_model)
            
            if final_state and decision:
                # Display final decision prominently
                st.markdown("## 🎯 Final Trading Decision")
                st.markdown(f"<div class='decision-box'><h3>{decision}</h3></div>", unsafe_allow_html=True)
                
                # Display detailed analysis in tabs
                tab1, tab2, tab3, tab4 = st.tabs(["📊 Fundamentals & News", "🤔 Investment Debate", "⚠️ Risk Analysis", "📈 Raw Data"])
                
                with tab1:
                    display_fundamentals_and_news(final_state)
                
                with tab2:
                    display_investment_debate(final_state)
                
                with tab3:
                    display_risk_analysis(final_state)
                
                with tab4:
                    st.markdown("### 📋 Complete Analysis Data")
                    st.json(final_state)
    
    # Information section
    with st.expander("ℹ️ About TradingAgents"):
        st.markdown("""
        **TradingAgents** is a multi-agent trading framework that mirrors the dynamics of real-world trading firms.
        
        **Agent Types:**
        - 💰 **Fundamentals Analyst**: Evaluates company financials and performance metrics over the past year
        - 📰 **News Analyst**: Monitors global news and macroeconomic indicators over the past year
        
        **Decision Process:**
        1. Individual agents analyze the stock from different perspectives
        2. Bull and Bear researchers debate the findings
        3. Trader agent makes investment decisions
        4. Risk management team evaluates and approves/rejects the proposal
        
        **GLM Integration:**
        This app uses GLM (General Language Model) from BigModel as the underlying AI model for all agents, providing intelligent analysis and decision-making capabilities.
        **Fundamental-Only Analysis:**
        This configuration focuses on fundamental analysis and news analysis over extended time periods (past year) rather than short-term technical indicators.
        """)


if __name__ == "__main__":
    main()