# TradingAgents with GLM Integration

A Streamlit application that integrates the TradingAgents framework by Tauric Research with GLM (General Language Model) from BigModel. This allows you to run sophisticated multi-agent trading analysis using GLM 4.6 as the underlying AI model.

## 🚀 Features

- **Multi-Agent Trading Framework**: Leverages specialized AI agents for comprehensive market analysis
- **GLM Integration**: Uses GLM 4.6 for intelligent analysis and decision-making
- **Interactive Streamlit Interface**: User-friendly web interface for running analyses
- **Real-time Analysis**: Analyze any stock on any date with up-to-date data
- **Comprehensive Reports**: Detailed insights from multiple analytical perspectives

## 🤖 Trading Agents

The framework includes several specialized agents:

### Analyst Team

- **📈 Market Analyst**: Analyzes technical indicators and market patterns
- **💭 Sentiment Analyst**: Evaluates social media and public sentiment
- **📰 News Analyst**: Monitors global news and macroeconomic indicators
- **💰 Fundamentals Analyst**: Evaluates company financials and performance metrics

### Research Team

- **🐂 Bull Researcher**: Presents optimistic investment arguments
- **🐻 Bear Researcher**: Presents cautious investment arguments

### Decision Team

- **📊 Trader Agent**: Makes final investment decisions based on all analyses
- **⚠️ Risk Management**: Evaluates and approves/rejects trading proposals

## 📋 Prerequisites

- Python 3.10 or higher
- GLM API key from [BigModel](https://bigmodel.cn/)
- Git

## 🛠️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/TauricResearch/TradingAgents.git
cd TradingAgents
```

### 2. Set Up Python Environment

```bash
# Create virtual environment
python -m venv tradingagents_env

# Activate virtual environment
# On Windows:
tradingagents_env\Scripts\activate
# On macOS/Linux:
source tradingagents_env/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure API Keys

Create a `.env` file based on the example:

```bash
cp .env.example .env
```

Edit the `.env` file and add your GLM API key:

```env
GLM_API_KEY=your_glm_api_key_here
```

### 4. Get GLM API Key

1. Visit [BigModel](https://bigmodel.cn/)
2. Create an account and verify your identity
3. Navigate to the API Keys section
4. Generate a new API key
5. Copy and paste it into your `.env` file

## 🚀 Usage

### Option 1: Streamlit Web Interface (Recommended)

```bash
streamlit run streamlit_trading_app.py
```

This will launch a web interface in your browser where you can:

- Enter your GLM API key
- Select stock tickers
- Choose analysis dates
- Configure model parameters
- View comprehensive analysis results

### Option 2: Command Line Script

```bash
python start_agents.py
```

This interactive script will prompt you for:

- GLM API key
- Stock ticker symbol
- Analysis date
- Model selection

### Option 3: Python Code Integration

```python
from tradingagents.graph.trading_graph import TradingAgentsGraph
from glm_provider import GLMProvider

# Initialize GLM provider
api_key = "your_glm_api_key_here"
config = GLMProvider.create_glm_config("glm-4.6")

# Run analysis
ta = TradingAgentsGraph(debug=True, config=config)
final_state, decision = ta.propagate("NVDA", "2024-05-10")
print(decision)
```

## 📊 Analysis Output

The application provides:

1. **Final Trading Decision**: Clear buy/sell/hold recommendation
2. **Agent Reports**: Detailed analysis from each specialized agent
3. **Investment Debate**: Bull vs Bear researcher arguments
4. **Risk Assessment**: Risk management team evaluation
5. **Raw Data**: Complete analysis data for further processing

## ⚙️ Configuration

### Model Options

- `glm-4.6`: Latest and most capable model (recommended)
- `glm-4`: High-performance model
- `glm-3-turbo`: Fast and cost-effective model

### Data Sources

The framework supports multiple data providers:

- **Yahoo Finance** (free, default)
- **Alpha Vantage** (requires API key)
- **FinnHub** (requires API key)

### Advanced Settings

- **Debate Rounds**: Control the depth of agent discussions
- **Debug Mode**: Enable detailed logging
- **Data Caching**: Toggle between real-time and cached data

## 🔧 Troubleshooting

### Common Issues

1. **API Key Errors**

   - Ensure your GLM API key is correctly set in the `.env` file
   - Verify the API key has sufficient credits

2. **Import Errors**

   - Make sure you're in the correct directory
   - Verify all dependencies are installed: `pip install -r requirements.txt`

3. **Data Access Issues**

   - Some data sources require API keys (Alpha Vantage, FinnHub)
   - Yahoo Finance may have rate limits for frequent requests

4. **Memory Issues**
   - Reduce the number of debate rounds
   - Use a smaller model (glm-3-turbo)
   - Enable data caching to reduce API calls

### Performance Tips

- Use `glm-3-turbo` for faster, cheaper analyses
- Limit debate rounds to 1-2 for quicker results
- Enable data caching when analyzing the same stocks repeatedly

## 📚 Documentation

- [TradingAgents Original Repository](https://github.com/TauricResearch/TradingAgents)
- [GLM Documentation](https://open.bigmodel.cn/)
- [Streamlit Documentation](https://docs.streamlit.io/)

## ⚠️ Disclaimer

This framework is designed for research and educational purposes only. Trading performance may vary based on many factors, including:

- Chosen language models
- Model temperature settings
- Trading periods
- Data quality
- Market conditions

**This is not financial, investment, or trading advice.** Always conduct your own research and consult with qualified financial professionals before making investment decisions.

## 🤝 Contributing

We welcome contributions! Please feel free to submit issues, feature requests, or pull requests to improve the integration.

## 📄 License

This project builds upon TradingAgents by Tauric Research. Please refer to the original project's license for usage terms.

## 🙏 Acknowledgments

- [Tauric Research](https://github.com/TauricResearch) for the original TradingAgents framework
- [BigModel](https://bigmodel.cn/) for providing the GLM API
- The open-source community for the various data providers and tools used in this project
