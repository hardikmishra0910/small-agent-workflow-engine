"""
Tool registry for managing available tools in workflows.
"""

from typing import Dict, Callable, Any
import inspect


class ToolRegistry:
    """Registry for managing workflow tools."""
    
    def __init__(self):
        self.tools: Dict[str, Callable] = {}
    
    def register(self, name: str, func: Callable) -> None:
        """Register a tool function."""
        self.tools[name] = func
    
    def get(self, name: str) -> Callable:
        """Get a registered tool."""
        if name not in self.tools:
            raise ValueError(f"Tool '{name}' not found in registry")
        return self.tools[name]
    
    def list_tools(self) -> Dict[str, str]:
        """List all registered tools with their signatures."""
        result = {}
        for name, func in self.tools.items():
            try:
                sig = inspect.signature(func)
                result[name] = f"{name}{sig}"
            except Exception:
                result[name] = name
        return result
    
    def call_tool(self, name: str, **kwargs) -> Any:
        """Call a registered tool with parameters."""
        tool = self.get(name)
        return tool(**kwargs)


# Global tool registry instance
tool_registry = ToolRegistry()