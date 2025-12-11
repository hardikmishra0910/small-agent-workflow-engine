"""
Test script to demonstrate the code review workflow.
"""

import asyncio
import json
from app.core.engine import workflow_engine
from app.workflows.code_review import create_code_review_workflow, get_sample_initial_state
from app.tools.code_tools import register_code_tools
from app.core.registry import tool_registry


async def test_code_review_workflow():
    """Test the code review workflow end-to-end."""
    
    # Register tools
    register_code_tools(tool_registry)
    
    # Create workflow
    workflow_def = create_code_review_workflow()
    graph_id = workflow_engine.create_workflow("Code Review", workflow_def)
    
    print(f"Created workflow with ID: {graph_id}")
    
    # Get sample code to review
    initial_state = get_sample_initial_state()
    
    print("\nInitial state:")
    print(json.dumps(initial_state, indent=2))
    
    # Run workflow
    run_id = await workflow_engine.run_workflow(graph_id, initial_state)
    
    print(f"\nStarted workflow run with ID: {run_id}")
    
    # Wait for completion and check results
    await asyncio.sleep(2)  # Give it time to complete
    
    from app.core.storage import storage
    run = storage.get_run(run_id)
    
    print(f"\nWorkflow Status: {run.status}")
    print(f"Final State:")
    print(json.dumps(run.current_state, indent=2))
    
    print(f"\nExecution Log:")
    for log_entry in run.execution_log:
        print(f"Step {log_entry.step}: {log_entry.action} at {log_entry.node_id}")
        if log_entry.error:
            print(f"  Error: {log_entry.error}")


if __name__ == "__main__":
    asyncio.run(test_code_review_workflow())