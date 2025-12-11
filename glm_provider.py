"""
GLM Provider for TradingAgents
This module provides GLM integration for the TradingAgents framework
"""

import os
from typing import Dict, Any
from langchain_openai import ChatOpenAI


class GLMProvider:
    """GLM provider implementation using OpenAI-compatible interface"""
    
    def __init__(self, api_key: str, model_name: str = "glm-4.6", base_url: str = "https://api.z.ai/api/paas/v4"):
        """
        Initialize GLM provider
        
        Args:
            api_key: GLM API key
            model_name: Model name (default: glm-4.6)
            base_url: GLM API base URL
        """
        self.api_key = api_key
        self.model_name = model_name
        self.base_url = base_url
    
    def get_chat_model(self, temperature: float = 0.7) -> ChatOpenAI:
        """
        Get a ChatOpenAI instance configured for GLM
        
        Args:
            temperature: Model temperature
            
        Returns:
            ChatOpenAI instance configured for GLM
        """
        return ChatOpenAI(
            model=self.model_name,
            openai_api_key=self.api_key,
            openai_api_base=self.base_url,
            temperature=temperature
        )
    
    @staticmethod
    def create_glm_config(model_name: str = "glm-4.6") -> Dict[str, Any]:
        """
        Create a configuration dictionary for GLM
        
        Args:
            model_name: Model name (default: glm-4.6)
            
        Returns:
            Configuration dictionary
        """
        # Read API key from environment variable
        api_key = os.getenv("GLM_API_KEY")
        
        if not api_key:
            raise ValueError("GLM_API_KEY environment variable is required")
        
        return {
            "llm_provider": "openai",
            "deep_think_llm": model_name,
            "quick_think_llm": model_name,
            "backend_url": "https://api.z.ai/api/paas/v4",
            "glm_api_key": api_key,
        }