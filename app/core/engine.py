"""
Core workflow engine implementation.
"""

from typing import Dict, Any, Optional, List, Union
import uuid
from datetime import datetime
import asyncio

from app.models.workflow import (
    WorkflowDefinition, NodeDefinition, WorkflowRun, 
    ExecutionLog, EdgeCondition, NodeType
)
from app.models.state import WorkflowState
from app.core.registry import tool_registry
from app.core.storage import storage


class WorkflowEngine:
    """Core engine for executing workflows."""
    
    def __init__(self):
        self.registry = tool_registry
        self.storage = storage
    
    def create_workflow(self, name: str, workflow: WorkflowDefinition, 
                       description: Optional[str] = None) -> str:
        """Create and store a new workflow."""
        graph_id = str(uuid.uuid4())
        self.storage.store_workflow(graph_id, workflow)
        return graph_id
    
    async def run_workflow(self, graph_id: str, initial_state: Dict[str, Any]) -> str:
        """Start executing a workflow."""
        workflow = self.storage.get_workflow(graph_id)
        if not workflow:
            raise ValueError(f"Workflow {graph_id} not found")
        
        run_id = str(uuid.uuid4())
        state = WorkflowState(data=initial_state)
        
        run = WorkflowRun(
            run_id=run_id,
            graph_id=graph_id,
            status="running",
            current_node=workflow.start_node,
            current_state=state.dict(),
            created_at=datetime.now().isoformat()
        )
        
        self.storage.store_run(run_id, run)
        
        # Execute workflow in background
        asyncio.create_task(self._execute_workflow(run_id, workflow, state))
        
        return run_id    

    async def _execute_workflow(self, run_id: str, workflow: WorkflowDefinition, 
                               state: WorkflowState) -> None:
        """Execute the workflow steps."""
        try:
            current_node_id = workflow.start_node
            step = 0
            
            while current_node_id and current_node_id not in workflow.end_nodes:
                step += 1
                node = self._find_node(workflow, current_node_id)
                if not node:
                    raise ValueError(f"Node {current_node_id} not found")
                
                # Log execution step
                log_entry = ExecutionLog(
                    step=step,
                    node_id=current_node_id,
                    action=f"Executing {node.type.value} node",
                    timestamp=datetime.now().isoformat(),
                    input_state=state.dict(),
                    output_state={}
                )
                
                try:
                    # Execute node
                    if node.type == NodeType.FUNCTION:
                        await self._execute_function_node(node, state)
                    elif node.type == NodeType.CONDITION:
                        pass  # Condition logic handled in next node selection
                    elif node.type == NodeType.LOOP:
                        await self._execute_loop_node(node, state, workflow)
                    
                    log_entry.output_state = state.dict()
                    
                    # Update run state
                    run = self.storage.get_run(run_id)
                    run.current_state = state.dict()
                    run.execution_log.append(log_entry)
                    run.current_node = current_node_id
                    self.storage.update_run(run_id, run)
                    
                    # Determine next node
                    current_node_id = self._get_next_node(workflow, current_node_id, state)
                    
                except Exception as e:
                    log_entry.error = str(e)
                    run = self.storage.get_run(run_id)
                    run.status = "failed"
                    run.execution_log.append(log_entry)
                    self.storage.update_run(run_id, run)
                    return
            
            # Mark as completed
            run = self.storage.get_run(run_id)
            run.status = "completed"
            run.completed_at = datetime.now().isoformat()
            self.storage.update_run(run_id, run)
            
        except Exception as e:
            run = self.storage.get_run(run_id)
            run.status = "failed"
            self.storage.update_run(run_id, run) 
   
    async def _execute_function_node(self, node: NodeDefinition, state: WorkflowState) -> None:
        """Execute a function node."""
        if node.tool_name:
            # Call registered tool
            result = self.registry.call_tool(node.tool_name, state=state, **node.parameters)
            if isinstance(result, dict):
                state.update(result)
        elif node.function_name:
            # Call built-in function (could be extended)
            pass
    
    async def _execute_loop_node(self, node: NodeDefinition, state: WorkflowState, 
                                workflow: WorkflowDefinition) -> None:
        """Execute a loop node."""
        iterations = 0
        while iterations < node.max_iterations:
            # Check loop condition
            if self._evaluate_condition(
                state, 
                node.loop_condition_field, 
                node.loop_condition_operator, 
                node.loop_condition_value
            ):
                break
            
            # Execute loop body (could be more sophisticated)
            iterations += 1
            await asyncio.sleep(0.1)  # Prevent blocking
    
    def _find_node(self, workflow: WorkflowDefinition, node_id: str) -> Optional[NodeDefinition]:
        """Find a node by ID in the workflow."""
        for node in workflow.nodes:
            if node.id == node_id:
                return node
        return None
    
    def _get_next_node(self, workflow: WorkflowDefinition, current_node_id: str, 
                      state: WorkflowState) -> Optional[str]:
        """Determine the next node to execute."""
        edges = workflow.edges.get(current_node_id)
        
        if not edges:
            return None
        
        # Simple string edge
        if isinstance(edges, str):
            return edges
        
        # Conditional edges
        if isinstance(edges, list):
            for edge in edges:
                if isinstance(edge, dict):
                    edge = EdgeCondition(**edge)
                
                if self._evaluate_condition(
                    state, edge.field, edge.operator, edge.value
                ):
                    return edge.target_node
        
        return None
    
    def _evaluate_condition(self, state: WorkflowState, field: str, 
                           operator: str, value: Any) -> bool:
        """Evaluate a condition against the current state."""
        if not field:
            return True
        
        state_value = state.get(field)
        
        if operator == "==":
            return state_value == value
        elif operator == "!=":
            return state_value != value
        elif operator == ">":
            return state_value > value
        elif operator == "<":
            return state_value < value
        elif operator == ">=":
            return state_value >= value
        elif operator == "<=":
            return state_value <= value
        elif operator == "in":
            return state_value in value
        elif operator == "not_in":
            return state_value not in value
        
        return False


# Global engine instance
workflow_engine = WorkflowEngine()