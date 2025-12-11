"""
Pydantic models for workflow definitions and execution.
"""

from typing import Dict, Any, List, Optional, Union
from pydantic import BaseModel, Field
from enum import Enum


class NodeType(str, Enum):
    FUNCTION = "function"
    CONDITION = "condition"
    LOOP = "loop"


class EdgeCondition(BaseModel):
    """Defines a conditional edge between nodes."""
    field: str
    operator: str  # "==", "!=", ">", "<", ">=", "<=", "in", "not_in"
    value: Any
    target_node: str


class NodeDefinition(BaseModel):
    """Defines a single node in the workflow."""
    id: str
    type: NodeType = NodeType.FUNCTION
    tool_name: Optional[str] = None
    function_name: Optional[str] = None
    parameters: Dict[str, Any] = Field(default_factory=dict)
    
    # For conditional nodes
    condition_field: Optional[str] = None
    condition_operator: Optional[str] = None
    condition_value: Optional[Any] = None
    
    # For loop nodes
    loop_condition_field: Optional[str] = None
    loop_condition_operator: Optional[str] = None
    loop_condition_value: Optional[Any] = None
    max_iterations: int = 10


class WorkflowDefinition(BaseModel):
    """Defines a complete workflow graph."""
    nodes: List[NodeDefinition]
    edges: Dict[str, Union[str, List[EdgeCondition]]]  # Simple edges or conditional edges
    start_node: str
    end_nodes: List[str] = Field(default_factory=list)


class CreateWorkflowRequest(BaseModel):
    """Request model for creating a workflow."""
    name: str
    description: Optional[str] = None
    workflow: WorkflowDefinition


class RunWorkflowRequest(BaseModel):
    """Request model for running a workflow."""
    graph_id: str
    initial_state: Dict[str, Any]


class ExecutionLog(BaseModel):
    """Log entry for workflow execution."""
    step: int
    node_id: str
    action: str
    timestamp: str
    input_state: Dict[str, Any]
    output_state: Dict[str, Any]
    error: Optional[str] = None


class WorkflowRun(BaseModel):
    """Represents a workflow execution."""
    run_id: str
    graph_id: str
    status: str  # "running", "completed", "failed"
    current_node: Optional[str] = None
    current_state: Dict[str, Any]
    execution_log: List[ExecutionLog] = Field(default_factory=list)
    created_at: str
    completed_at: Optional[str] = None