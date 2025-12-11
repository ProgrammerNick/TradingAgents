# Embedding Model Test Scripts

This directory contains test scripts to validate the embedding functionality used in the `FinancialSituationMemory` class.

## Files

1. **test_embedding_model.py** - Comprehensive test script that tests multiple embedding models (OpenAI, GLM, and local Ollama)
2. **test_memory_embedding.py** - Focused test script that uses the project's default configuration to test the memory embedding functionality

## Prerequisites

Before running the tests, make sure you have:

1. Required Python packages installed (see requirements.txt)
2. API keys configured in your `.env` file:
   - For GLM: `GLM_API_KEY=your-api-key-here`
   - For OpenAI: `OPENAI_API_KEY=your-openai-key-here`
   - For local Ollama: No API key needed, but Ollama must be running

The test scripts automatically load environment variables from the `.env` file in your project root.

## Running the Tests

### Option 1: Run the focused memory test (Recommended)

This test uses your project's default configuration and focuses on testing the memory embedding functionality:

```bash
# Make sure your .env file contains the API key
# The test will automatically load it from .env
python test_memory_embedding.py
```

### Option 2: Run the comprehensive test

This test checks multiple embedding models and providers:

```bash
# Make sure your .env file contains the API keys
# The test will automatically load them from .env
python test_embedding_model.py
```

## What the Tests Check

### test_memory_embedding.py

1. **Basic Functionality**:

   - Initializes FinancialSituationMemory with the project's configuration
   - Tests single text embedding generation
   - Measures embedding dimensions and generation time

2. **Memory Operations**:

   - Adds financial situations and recommendations to memory
   - Tests memory queries with similarity matching
   - Verifies that relevant recommendations are returned

3. **Embedding Quality**:

   - Tests semantic similarity between related and unrelated texts
   - Verifies that similar texts have higher similarity scores
   - Checks embedding consistency (same text should produce same embedding)

4. **Performance**:
   - Measures batch embedding performance
   - Reports average time per embedding generation

### test_embedding_model.py

This script tests multiple embedding configurations:

- OpenAI (text-embedding-3-small)
- GLM (embedding-2)
- Local Ollama (nomic-embed-text)

For each configuration, it tests:

- Single text embedding
- Adding situations to memory
- Querying memory for recommendations
- Semantic similarity quality

## Understanding the Output

### Success Indicators

- ✅ Checkmarks indicate successful operations
- Similarity scores close to 1.0 for similar texts indicate good semantic understanding
- Lower similarity scores for different texts indicate good discrimination
- Consistency scores of 1.0 indicate stable embeddings

### Performance Metrics

- **Embedding Dimension**: Size of the embedding vector (varies by model)
- **Generation Time**: Time taken to generate a single embedding
- **Query Time**: Time taken to search memory and return matches
- **Similarity Score**: How closely a query matches stored situations (0-1 scale)

### Quality Indicators

- Similar texts should have higher similarity scores than related texts
- Related texts should have higher similarity scores than different texts
- The same text should always produce the same embedding (consistency = 1.0)

## Troubleshooting

### Common Issues

1. **API Key Not Found**:

   ```
   ⚠️  GLM_API_KEY not found in environment variables.
   ```

   **Solution**: Set the appropriate environment variable before running the test.

2. **Connection Errors**:

   ```
   ❌ Error during testing: Connection error
   ```

   **Solution**: Check your internet connection and API endpoint availability.

3. **Import Errors**:
   ```
   ModuleNotFoundError: No module named 'tradingagents'
   ```
   **Solution**: Make sure you're running the script from the project root directory.

### Debug Mode

For more detailed error information, you can modify the test scripts to enable debug mode by adding:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## Integration with Your Project

These tests validate the same embedding functionality used in your TradingAgents project. The `FinancialSituationMemory` class is used by various agents in your system to:

- Store and retrieve financial situations and recommendations
- Match current market conditions to historical patterns
- Provide context-aware recommendations based on similar situations

By ensuring the embedding model works correctly, you're validating a core component of your trading agents' memory and decision-making capabilities.
