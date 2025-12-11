"""
State models for workflow execution.
"""

from typing import Dict, Any, Optional
from pydantic import BaseModel


class WorkflowState(BaseModel):
    """Base state model that flows through workflow nodes."""
    data: Dict[str, Any] = {}
    metadata: Dict[str, Any] = {}
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get a value from the state data."""
        return self.data.get(key, default)
    
    def set(self, key: str, value: Any) -> None:
        """Set a value in the state data."""
        self.data[key] = value
    
    def update(self, updates: Dict[str, Any]) -> None:
        """Update multiple values in the state data."""
        self.data.update(updates)
    
    def set_metadata(self, key: str, value: Any) -> None:
        """Set metadata value."""
        self.metadata[key] = value
    
    def get_metadata(self, key: str, default: Any = None) -> Any:
        """Get metadata value."""
        return self.metadata.get(key, default)