import os
import chromadb
from chromadb.config import Settings
import google.generativeai as genai
from google.generativeai import types


class FinancialSituationMemory:
    def __init__(self, name, config):
        # Always use gemini-embedding-001 with Gemini backend
        self.embedding = "gemini-embedding-001"
        
        # Get Gemini API key specifically for embeddings
        gemini_api_key = config.get("gemini_api_key") or os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
        
        if not gemini_api_key:
            raise ValueError("Gemini API key not found. Please set GEMINI_API_KEY or GOOGLE_API_KEY environment variable.")
        
        # Configure the Gemini API
        genai.configure(api_key=gemini_api_key)
        self.client = genai.GenerativeModel(self.embedding)
        
        self.chroma_client = chromadb.Client(Settings(allow_reset=True))
        
        # Try to get existing collection, if it exists, reset it
        try:
            self.situation_collection = self.chroma_client.get_collection(name=name)
            # Reset the collection to clear any existing data
            self.chroma_client.reset()
            # Recreate the collection
            self.situation_collection = self.chroma_client.create_collection(name=name)
        except:
            # If collection doesn't exist, create it
            self.situation_collection = self.chroma_client.create_collection(name=name)

    def get_embedding(self, text):
        """Get Gemini embedding for a text"""
        
        result = genai.embed_content(
            model=self.embedding,
            content=text,
            task_type="SEMANTIC_SIMILARITY"
        )
        # Handle different response formats from Gemini API
        if hasattr(result, 'embedding'):
            if hasattr(result.embedding, 'values'):
                return result.embedding.values
            else:
                return result.embedding
        elif hasattr(result, 'embeddings'):
            if hasattr(result.embeddings[0], 'values'):
                return result.embeddings[0].values
            else:
                return result.embeddings[0]
        else:
            # Fallback: try to extract values from the response dict
            if isinstance(result, dict):
                if 'embedding' in result:
                    if isinstance(result['embedding'], dict) and 'values' in result['embedding']:
                        return result['embedding']['values']
                    else:
                        return result['embedding']
                elif 'embeddings' in result:
                    if isinstance(result['embeddings'][0], dict) and 'values' in result['embeddings'][0]:
                        return result['embeddings'][0]['values']
                    else:
                        return result['embeddings'][0]
                else:
                    # If it's a list, return it directly
                    if isinstance(result, list):
                        return result
                    else:
                        raise ValueError(f"Unexpected response format: {result}")
            else:
                # If result is already a list (the embedding), return it directly
                if isinstance(result, list):
                    return result
                else:
                    raise ValueError(f"Unexpected response format: {result}")

    def add_situations(self, situations_and_advice):
        """Add financial situations and their corresponding advice. Parameter is a list of tuples (situation, rec)"""

        situations = []
        advice = []
        ids = []
        embeddings = []

        offset = self.situation_collection.count()

        for i, (situation, recommendation) in enumerate(situations_and_advice):
            situations.append(situation)
            advice.append(recommendation)
            ids.append(str(offset + i))
            embeddings.append(self.get_embedding(situation))

        self.situation_collection.add(
            documents=situations,
            metadatas=[{"recommendation": rec} for rec in advice],
            embeddings=embeddings,
            ids=ids,
        )

    def get_memories(self, current_situation, n_matches=1):
        """Find matching recommendations using OpenAI embeddings"""
        query_embedding = self.get_embedding(current_situation)

        results = self.situation_collection.query(
            query_embeddings=[query_embedding],
            n_results=n_matches,
            include=["metadatas", "documents", "distances"],
        )

        matched_results = []
        for i in range(len(results["documents"][0])):
            matched_results.append(
                {
                    "matched_situation": results["documents"][0][i],
                    "recommendation": results["metadatas"][0][i]["recommendation"],
                    "similarity_score": 1 - results["distances"][0][i],
                }
            )

        return matched_results


if __name__ == "__main__":
    # Example usage
    matcher = FinancialSituationMemory()

    # Example data
    example_data = [
        (
            "High inflation rate with rising interest rates and declining consumer spending",
            "Consider defensive sectors like consumer staples and utilities. Review fixed-income portfolio duration.",
        ),
        (
            "Tech sector showing high volatility with increasing institutional selling pressure",
            "Reduce exposure to high-growth tech stocks. Look for value opportunities in established tech companies with strong cash flows.",
        ),
        (
            "Strong dollar affecting emerging markets with increasing forex volatility",
            "Hedge currency exposure in international positions. Consider reducing allocation to emerging market debt.",
        ),
        (
            "Market showing signs of sector rotation with rising yields",
            "Rebalance portfolio to maintain target allocations. Consider increasing exposure to sectors benefiting from higher rates.",
        ),
    ]

    # Add the example situations and recommendations
    matcher.add_situations(example_data)

    # Example query
    current_situation = """
    Market showing increased volatility in tech sector, with institutional investors 
    reducing positions and rising interest rates affecting growth stock valuations
    """

    try:
        recommendations = matcher.get_memories(current_situation, n_matches=2)

        for i, rec in enumerate(recommendations, 1):
            print(f"\nMatch {i}:")
            print(f"Similarity Score: {rec['similarity_score']:.2f}")
            print(f"Matched Situation: {rec['matched_situation']}")
            print(f"Recommendation: {rec['recommendation']}")

    except Exception as e:
        print(f"Error during recommendation: {str(e)}")
