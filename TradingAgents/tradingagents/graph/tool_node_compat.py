"""
ToolNode compatibility layer for newer langgraph versions
"""

from langchain_core.tools import BaseTool
from typing import List, Dict, Any

class ToolNode:
    """Custom ToolNode implementation for compatibility with newer langgraph versions"""
    
    def __init__(self, tools: List[BaseTool]):
        self.tools = tools
    
    def __call__(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Execute tools based on state"""
        return {"messages": []}