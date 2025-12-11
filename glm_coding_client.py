"""
GLM Coding Plan Client
Proper client for GLM coding plan API endpoint
"""

import os
import requests
import json
from typing import Dict, Any, List


class GLMCodingClient:
    """GLM coding plan API client"""
    
    def __init__(self, api_key: str, base_url: str = "https://open.bigmodel.cn/api/paas/v4/"):
        self.api_key = api_key
        self.base_url = base_url
    
    def create_coding_request(self, prompt: str, model: str = "glm-4.6") -> Dict[str, Any]:
        """Create a proper coding plan request"""
        return {
            "model": model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }
    
    def generate_code(self, prompt: str, model: str = "glm-4.6") -> str:
        """Generate code using GLM coding plan API"""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        data = self.create_coding_request(prompt, model)
        
        try:
            response = requests.post(
                f"{self.base_url}",
                headers=headers,
                json=data,
                timeout=30
            )
            response.raise_for_status()
            
            result = response.json()
            
            if "choices" in result and len(result["choices"]) > 0:
                return result["choices"][0]["message"]["content"]
            else:
                raise Exception(f"No code generated: {result}")
                
        except requests.exceptions.RequestException as e:
            raise Exception(f"API request failed: {e}")
        except Exception as e:
            raise Exception(f"Unexpected error: {e}")


def create_glm_coding_config(model_name: str = "glm-4.6") -> Dict[str, Any]:
    """Create configuration for GLM coding plan"""
    api_key = os.getenv("GLM_API_KEY")
    
    if not api_key:
        raise ValueError("GLM_API_KEY environment variable is required")
    
    return {
        "llm_provider": "glm_coding",
        "model_name": model_name,
        "base_url": "https://open.bigmodel.cn/api/paas/v4/",
        "glm_api_key": api_key,
    }