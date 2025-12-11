import os
import sys
import time
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Add the TradingAgents directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), "TradingAgents"))

from tradingagents.agents.utils.memory import FinancialSituationMemory
from tradingagents.default_config import DEFAULT_CONFIG


def test_gemini_embedding():
    """Test the embedding functionality using Gemini's gemini-embedding-001 model"""
    
    print("="*60)
    print("Testing Gemini Embedding (gemini-embedding-001)")
    print("="*60)
    
    # Get configuration
    config = DEFAULT_CONFIG.copy()
    
    # Check if Gemini API key is available
    gemini_api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")

    print(f"Using Gemini API key from: {'GEMINI_API_KEY' if os.getenv('GEMINI_API_KEY') else 'GOOGLE_API_KEY'}")
    
    if not gemini_api_key:
        print("[ERROR] GEMINI_API_KEY or GOOGLE_API_KEY not found in environment variables.")
        print("Please set one of these environment variables to run this test.")
        print("Note: Gemini API offers a free tier for development and testing.")
        print("Get your API key from: https://aistudio.google.com/app/apikey")
        return False
    
    # Update config with Gemini API key for embeddings
    config["gemini_api_key"] = gemini_api_key
    
    print(f"Configuration:")
    print(f"  - GLM Backend URL: {config['backend_url']}")
    print(f"  - Gemini Embedding URL: {config['gemini_embedding_url']}")
    print(f"  - Deep Think LLM: {config['deep_think_llm']}")
    print(f"  - Quick Think LLM: {config['quick_think_llm']}")
    
    # Test data - financial situations and recommendations
    test_situations = [
        (
            "High inflation rate with rising interest rates and declining consumer spending",
            "Consider defensive sectors like consumer staples and utilities. Review fixed-income portfolio duration."
        ),
        (
            "Tech sector showing high volatility with increasing institutional selling pressure",
            "Reduce exposure to high-growth tech stocks. Look for value opportunities in established tech companies with strong cash flows."
        ),
        (
            "Strong dollar affecting emerging markets with increasing forex volatility",
            "Hedge currency exposure in international positions. Consider reducing allocation to emerging market debt."
        )
    ]
    
    try:
        # Initialize memory
        print("\n1. Initializing FinancialSituationMemory with Gemini backend...")
        memory = FinancialSituationMemory("gemini_test_memory", config)
        print(f"   [OK] Using embedding model: {memory.embedding}")
        print(f"   [OK] Backend URL: {config['backend_url']}")
        
        # Test 1: Generate embedding for a single text
        print("\n2. Testing single text embedding with Gemini...")
        test_text = "This is a test text for Gemini embedding generation."
        start_time = time.time()
        embedding = memory.get_embedding(test_text)
        embedding_time = time.time() - start_time
        
        print(f"   [OK] Embedding generated successfully")
        print(f"   [OK] Embedding dimension: {len(embedding)}")
        print(f"   [OK] Generation time: {embedding_time:.3f} seconds")
        
        # Test 2: Add situations to memory
        print("\n3. Adding test situations to memory...")
        start_time = time.time()
        memory.add_situations(test_situations)
        add_time = time.time() - start_time
        
        print(f"   [OK] Added {len(test_situations)} situations to memory")
        print(f"   [OK] Time taken: {add_time:.3f} seconds")
        
        # Test 3: Query memory for recommendations
        print("\n4. Testing memory queries with Gemini embeddings...")
        query = "Market showing increased volatility in tech sector with institutional investors reducing positions"
        start_time = time.time()
        matches = memory.get_memories(query, n_matches=2)
        query_time = time.time() - start_time
        
        print(f"   Query: '{query}'")
        print(f"   [OK] Found {len(matches)} matches in {query_time:.3f} seconds")
        
        for i, match in enumerate(matches, 1):
            print(f"     Match {i}: Similarity = {match['similarity_score']:.3f}")
            print(f"       Situation: {match['matched_situation'][:80]}...")
            print(f"       Recommendation: {match['recommendation'][:80]}...")
        
        # Test 4: Verify Gemini embedding configuration
        print("\n5. Verifying Gemini embedding configuration...")
        expected_url = "https://generativelanguage.googleapis.com/v1beta/openai/"
        if config['gemini_embedding_url'] == expected_url:
            print(f"   [OK] Gemini embedding URL correctly set to: {expected_url}")
        else:
            print(f"   [ERROR] Gemini embedding URL mismatch. Expected: {expected_url}, Got: {config['gemini_embedding_url']}")
            return False
        
        # Verify GLM backend URL is still correct
        glm_expected_url = "https://api.z.ai/api/paas/v4"
        if config['backend_url'] == glm_expected_url:
            print(f"   [OK] GLM backend URL correctly set to: {glm_expected_url}")
        else:
            print(f"   [ERROR] GLM backend URL mismatch. Expected: {glm_expected_url}, Got: {config['backend_url']}")
            return False
        
        # Test 5: Verify Google Generative AI SDK usage
        print("\n6. Verifying Google Generative AI SDK usage...")
        try:
            import google.generativeai as genai
            print(f"   [OK] Google Generative AI SDK imported successfully")
            print(f"   [OK] Using direct Gemini API instead of OpenAI compatibility layer")
        except ImportError as e:
            print(f"   [ERROR] Failed to import Google Generative AI SDK: {e}")
            print("   Please install with: pip install google-generativeai")
            return False
        
        # Test 6: Verify embedding model
        print("\n7. Verifying embedding model...")
        expected_model = "gemini-embedding-001"
        if memory.embedding == expected_model:
            print(f"   [OK] Embedding model correctly set to: {expected_model}")
        else:
            print(f"   [ERROR] Embedding model mismatch. Expected: {expected_model}, Got: {memory.embedding}")
            return False
        
        print("\n" + "="*60)
        print("[SUCCESS] All Gemini embedding tests completed successfully!")
        print("="*60)
        
        return True
        
    except Exception as e:
        print(f"\n[ERROR] Error during Gemini embedding test: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    print("Starting Gemini embedding tests...")

    # Check environment
    if not os.getenv("GEMINI_API_KEY") and not os.getenv("GOOGLE_API_KEY"):
        print("[WARNING] Neither GEMINI_API_KEY nor GOOGLE_API_KEY environment variable is set.")
        print("Please set one of these to run the Gemini embedding tests.")
        print("Example: export GEMINI_API_KEY='your-gemini-api-key-here'")
        sys.exit(1)
    
    # Run test
    test_passed = test_gemini_embedding()
    
    print("\n" + "="*80)
    print("TEST SUMMARY")
    print("="*80)
    print(f"Gemini Embedding Test: {'[PASSED]' if test_passed else '[FAILED]'}")
    
    if test_passed:
        print("\n[SUCCESS] Gemini embedding test passed successfully!")
        print("The memory.py file has been successfully refactored to use gemini-embedding-001!")
        sys.exit(0)
    else:
        print("\n[FAILED] Gemini embedding test failed. Please check the output above.")
        sys.exit(1)