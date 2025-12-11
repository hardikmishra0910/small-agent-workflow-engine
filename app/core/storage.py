"""
In-memory storage for workflows and runs.
"""

from typing import Dict, Optional
from app.models.workflow import WorkflowDefinition, WorkflowRun


class InMemoryStorage:
    """Simple in-memory storage for workflows and runs."""
    
    def __init__(self):
        self.workflows: Dict[str, WorkflowDefinition] = {}
        self.runs: Dict[str, WorkflowRun] = {}
    
    def store_workflow(self, graph_id: str, workflow: WorkflowDefinition) -> None:
        """Store a workflow definition."""
        self.workflows[graph_id] = workflow
    
    def get_workflow(self, graph_id: str) -> Optional[WorkflowDefinition]:
        """Retrieve a workflow definition."""
        return self.workflows.get(graph_id)
    
    def store_run(self, run_id: str, run: WorkflowRun) -> None:
        """Store a workflow run."""
        self.runs[run_id] = run
    
    def get_run(self, run_id: str) -> Optional[WorkflowRun]:
        """Retrieve a workflow run."""
        return self.runs.get(run_id)
    
    def update_run(self, run_id: str, run: WorkflowRun) -> None:
        """Update a workflow run."""
        self.runs[run_id] = run
    
    def list_workflows(self) -> Dict[str, WorkflowDefinition]:
        """List all stored workflows."""
        return self.workflows.copy()
    
    def list_runs(self) -> Dict[str, WorkflowRun]:
        """List all stored runs."""
        return self.runs.copy()


# Global storage instance
storage = InMemoryStorage()