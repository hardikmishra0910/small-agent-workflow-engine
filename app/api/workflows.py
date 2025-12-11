"""
FastAPI endpoints for workflow management.
"""

from typing import Dict, Any
from fastapi import APIRouter, HTTPException
from app.models.workflow import (
    CreateWorkflowRequest, RunWorkflowRequest, WorkflowRun
)
from app.core.engine import workflow_engine
from app.core.storage import storage

router = APIRouter()


@router.post("/create")
async def create_workflow(request: CreateWorkflowRequest) -> Dict[str, str]:
    """Create a new workflow graph."""
    try:
        graph_id = workflow_engine.create_workflow(
            name=request.name,
            workflow=request.workflow,
            description=request.description
        )
        return {"graph_id": graph_id, "message": "Workflow created successfully"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/run")
async def run_workflow(request: RunWorkflowRequest) -> Dict[str, str]:
    """Execute a workflow with initial state."""
    try:
        run_id = await workflow_engine.run_workflow(
            graph_id=request.graph_id,
            initial_state=request.initial_state
        )
        return {"run_id": run_id, "message": "Workflow execution started"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/state/{run_id}")
async def get_workflow_state(run_id: str) -> WorkflowRun:
    """Get the current state of a workflow run."""
    run = storage.get_run(run_id)
    if not run:
        raise HTTPException(status_code=404, detail="Workflow run not found")
    return run


@router.get("/list")
async def list_workflows() -> Dict[str, Any]:
    """List all stored workflows."""
    workflows = storage.list_workflows()
    return {"workflows": list(workflows.keys()), "count": len(workflows)}


@router.get("/runs")
async def list_runs() -> Dict[str, Any]:
    """List all workflow runs."""
    runs = storage.list_runs()
    return {"runs": list(runs.keys()), "count": len(runs)}