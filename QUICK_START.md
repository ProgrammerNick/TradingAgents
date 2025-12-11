# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get GLM API Key

1. Visit [BigModel](https://bigmodel.cn/)
2. Create an account and verify your identity
3. Navigate to API Keys section
4. Generate a new API key

### 3. Configure API Key

Create `.env` file:

```bash
cp .env.example .env
```

Edit `.env` and add your API key:

```env
GLM_API_KEY=your_glm_api_key_here
```

### 4. Run the Application

#### Option A: Streamlit Web App (Recommended)

```bash
streamlit run streamlit_trading_app.py
```

#### Option B: Command Line Interface

```bash
python start_agents.py
```

#### Option C: Test Setup

```bash
python simple_test.py
```

## 📊 What You Can Do

- **Analyze any stock**: Enter ticker symbols like NVDA, AAPL, TSLA
- **Choose analysis dates**: Analyze stocks for specific dates
- **Configure models**: Select from GLM-4.6, GLM-4, or GLM-3-turbo
- **View detailed reports**: Get comprehensive analysis from multiple AI agents
- **Risk assessment**: Built-in risk management evaluation

## 🤖 Trading Agents

The system uses specialized AI agents:

1. **Market Analyst** - Technical analysis and indicators
2. **Sentiment Analyst** - Social media and public sentiment
3. **News Analyst** - Global news and macroeconomic factors
4. **Fundamentals Analyst** - Company financials and metrics
5. **Bull/Bear Researchers** - Debate investment pros and cons
6. **Trader Agent** - Makes final trading decisions
7. **Risk Management** - Evaluates and approves proposals

## 🎯 Example Usage

1. Open the Streamlit app
2. Enter your GLM API key
3. Type "NVDA" in the ticker field
4. Select a date (e.g., yesterday)
5. Choose "glm-4.6" model
6. Click "Run Trading Analysis"
7. Review the comprehensive report

## ⚠️ Important Notes

- This is for research and educational purposes only
- Not financial advice - always do your own research
- GLM API costs money based on usage
- Start with smaller models (glm-3-turbo) to save costs

## 🔧 Troubleshooting

**Import Errors**: Make sure all dependencies are installed

```bash
pip install -r requirements.txt
```

**API Key Issues**: Verify your GLM API key is correct and has credits

**Performance**: Use smaller models or reduce debate rounds for faster results

**Data Issues**: Some features may require additional API keys (Alpha Vantage, FinnHub)

## 📚 Learn More

- [Full Documentation](README.md)
- [TradingAgents Original Repository](https://github.com/TauricResearch/TradingAgents)
- [GLM Documentation](https://open.bigmodel.cn/)
