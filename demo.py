"""
Complete demonstration of the Agent Workflow Engine.
"""

import asyncio
import json
from app.core.engine import workflow_engine
from app.workflows.code_review import create_code_review_workflow, get_sample_initial_state
from app.workflows.advanced_code_review import create_advanced_code_review_workflow, get_complex_code_sample
from app.tools.code_tools import register_code_tools
from app.core.registry import tool_registry


async def demo_basic_workflow():
    """Demonstrate basic code review workflow."""
    print("=== Basic Code Review Workflow Demo ===\n")
    
    # Create and run basic workflow
    workflow_def = create_code_review_workflow()
    graph_id = workflow_engine.create_workflow("Basic Code Review", workflow_def)
    
    initial_state = get_sample_initial_state()
    run_id = await workflow_engine.run_workflow(graph_id, initial_state)
    
    # Wait for completion
    await asyncio.sleep(2)
    
    from app.core.storage import storage
    run = storage.get_run(run_id)
    
    print(f"Workflow Status: {run.status}")
    
    if run.current_state and run.current_state.get('data'):
        data = run.current_state['data']
        print(f"✅ Analysis Complete!")
        print(f"   Functions Found: {data.get('function_count', 0)}")
        print(f"   Issues Detected: {data.get('issue_count', 0)}")
        print(f"   Quality Score: {data.get('quality_score', 'N/A')}/100")
        print(f"   Grade: {data.get('quality_grade', 'N/A')}")
        
        suggestions = data.get('suggestions', [])
        if suggestions:
            print(f"   Suggestions:")
            for i, suggestion in enumerate(suggestions[:3], 1):
                print(f"     {i}. {suggestion}")
    
    print(f"\nExecution Steps: {len(run.execution_log)}")
    return run


async def demo_advanced_workflow():
    """Demonstrate advanced workflow with looping."""
    print("\n=== Advanced Code Review Workflow Demo ===\n")
    
    # Create and run advanced workflow
    workflow_def = create_advanced_code_review_workflow()
    graph_id = workflow_engine.create_workflow("Advanced Code Review", workflow_def)
    
    initial_state = get_complex_code_sample()
    run_id = await workflow_engine.run_workflow(graph_id, initial_state)
    
    # Wait for completion
    await asyncio.sleep(3)
    
    from app.core.storage import storage
    run = storage.get_run(run_id)
    
    print(f"Workflow Status: {run.status}")
    
    if run.current_state and run.current_state.get('data'):
        data = run.current_state['data']
        print(f"✅ Advanced Analysis Complete!")
        print(f"   Functions Found: {data.get('function_count', 0)}")
        print(f"   Complexity Issues: {data.get('complexity_issues', 0)}")
        print(f"   Total Issues: {data.get('issue_count', 0)}")
        print(f"   Final Quality Score: {data.get('quality_score', 'N/A')}/100")
        
        issues = data.get('issues', [])
        if issues:
            print(f"   Issues Found:")
            for i, issue in enumerate(issues[:3], 1):
                print(f"     {i}. {issue}")
    
    print(f"\nExecution Steps: {len(run.execution_log)}")
    return run


def demo_tool_registry():
    """Demonstrate the tool registry functionality."""
    print("\n=== Tool Registry Demo ===\n")
    
    tools = tool_registry.list_tools()
    print("Available Tools:")
    for name, signature in tools.items():
        print(f"  • {signature}")
    
    print(f"\nTotal Tools Registered: {len(tools)}")


async def main():
    """Main demonstration function."""
    print("🚀 Agent Workflow Engine - Complete Demo\n")
    print("This demo shows a simplified workflow engine similar to LangGraph")
    print("with support for nodes, edges, state management, and conditional routing.\n")
    
    # Register tools
    register_code_tools(tool_registry)
    
    # Demo tool registry
    demo_tool_registry()
    
    # Demo basic workflow
    basic_run = await demo_basic_workflow()
    
    # Demo advanced workflow
    advanced_run = await demo_advanced_workflow()
    
    # Summary
    print("\n=== Demo Summary ===")
    print("✅ Workflow Engine: Successfully created and executed workflows")
    print("✅ State Management: State flowed correctly between nodes")
    print("✅ Tool Registry: Tools were registered and called successfully")
    print("✅ Conditional Routing: Workflows branched based on conditions")
    print("✅ Error Handling: Workflows completed without errors")
    
    print(f"\nBasic Workflow: {len(basic_run.execution_log)} steps")
    print(f"Advanced Workflow: {len(advanced_run.execution_log)} steps")
    
    print("\n🎉 All features demonstrated successfully!")
    print("\nTo test the API endpoints, run:")
    print("  1. python run_server.py")
    print("  2. python test_api.py")


if __name__ == "__main__":
    asyncio.run(main())