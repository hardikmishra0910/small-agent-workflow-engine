"""
Example script showing how to use the workflow API.
"""

import requests
import json
import time

# API base URL
BASE_URL = "http://localhost:8000"

def create_sample_workflow():
    """Create a sample code review workflow via API."""
    
    workflow_data = {
        "name": "Code Review Workflow",
        "description": "Automated code review and quality assessment",
        "workflow": {
            "nodes": [
                {
                    "id": "extract_functions",
                    "type": "function",
                    "tool_name": "extract_functions"
                },
                {
                    "id": "check_complexity", 
                    "type": "function",
                    "tool_name": "check_complexity"
                },
                {
                    "id": "detect_issues",
                    "type": "function", 
                    "tool_name": "detect_issues"
                },
                {
                    "id": "suggest_improvements",
                    "type": "function",
                    "tool_name": "suggest_improvements"
                },
                {
                    "id": "calculate_quality_score",
                    "type": "function",
                    "tool_name": "calculate_quality_score"
                }
            ],
            "edges": {
                "extract_functions": "check_complexity",
                "check_complexity": "detect_issues",
                "detect_issues": "suggest_improvements", 
                "suggest_improvements": "calculate_quality_score"
            },
            "start_node": "extract_functions",
            "end_nodes": ["calculate_quality_score"]
        }
    }
    
    response = requests.post(f"{BASE_URL}/graph/create", json=workflow_data)
    return response.json()


def run_workflow_example(graph_id):
    """Run the workflow with sample code."""
    
    sample_code = '''
def hello_world():
    print("Hello, World!")  # TODO: Use logging instead
    return "Hello"

def complex_function(a, b, c, d, e, f, g, h, i, j):
    result = 0
    for x in range(a):
        for y in range(b):
            if x > y:
                result += x * y + c + d + e + f + g + h + i + j
            else:
                result -= x + y
    return result
'''
    
    run_data = {
        "graph_id": graph_id,
        "initial_state": {
            "code": sample_code,
            "filename": "example.py"
        }
    }
    
    response = requests.post(f"{BASE_URL}/graph/run", json=run_data)
    return response.json()


def check_workflow_status(run_id):
    """Check the status of a workflow run."""
    response = requests.get(f"{BASE_URL}/graph/state/{run_id}")
    return response.json()


def main():
    """Main example function."""
    print("=== Workflow Engine API Example ===\n")
    
    # Create workflow
    print("1. Creating workflow...")
    create_response = create_sample_workflow()
    print(f"Response: {create_response}")
    
    if "graph_id" not in create_response:
        print("Failed to create workflow")
        return
    
    graph_id = create_response["graph_id"]
    print(f"Created workflow with ID: {graph_id}\n")
    
    # Run workflow
    print("2. Running workflow...")
    run_response = run_workflow_example(graph_id)
    print(f"Response: {run_response}")
    
    if "run_id" not in run_response:
        print("Failed to start workflow")
        return
    
    run_id = run_response["run_id"]
    print(f"Started run with ID: {run_id}\n")
    
    # Check status
    print("3. Checking workflow status...")
    time.sleep(2)  # Wait for execution
    
    status_response = check_workflow_status(run_id)
    print(f"Status: {status_response['status']}")
    print(f"Current Node: {status_response.get('current_node', 'N/A')}")
    
    if status_response.get('current_state'):
        print("\nFinal Results:")
        state = status_response['current_state']['data']
        print(f"- Functions found: {state.get('function_count', 0)}")
        print(f"- Issues detected: {state.get('issue_count', 0)}")
        print(f"- Quality score: {state.get('quality_score', 'N/A')}")
        print(f"- Suggestions: {len(state.get('suggestions', []))}")


if __name__ == "__main__":
    main()