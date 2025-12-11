"""
Test script to verify all API endpoints work correctly.
"""

import requests
import json
import time

BASE_URL = "http://localhost:8000"

def test_health_endpoint():
    """Test the health endpoint."""
    print("Testing health endpoint...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Health check: {response.status_code} - {response.json()}")
    return response.status_code == 200

def test_create_workflow():
    """Test creating a workflow."""
    print("\nTesting workflow creation...")
    
    workflow_data = {
        "name": "Test Code Review",
        "description": "Test workflow for code review",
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
                }
            ],
            "edges": {
                "extract_functions": "check_complexity",
                "check_complexity": "detect_issues"
            },
            "start_node": "extract_functions",
            "end_nodes": ["detect_issues"]
        }
    }
    
    response = requests.post(f"{BASE_URL}/graph/create", json=workflow_data)
    print(f"Create workflow: {response.status_code} - {response.json()}")
    
    if response.status_code == 200:
        return response.json().get("graph_id")
    return None

def test_run_workflow(graph_id):
    """Test running a workflow."""
    print(f"\nTesting workflow execution with graph_id: {graph_id}")
    
    run_data = {
        "graph_id": graph_id,
        "initial_state": {
            "code": "def hello():\n    print('Hello World')\n    return 'hello'",
            "filename": "test.py"
        }
    }
    
    response = requests.post(f"{BASE_URL}/graph/run", json=run_data)
    print(f"Run workflow: {response.status_code} - {response.json()}")
    
    if response.status_code == 200:
        return response.json().get("run_id")
    return None

def test_get_workflow_state(run_id):
    """Test getting workflow state."""
    print(f"\nTesting workflow state retrieval for run_id: {run_id}")
    
    # Wait a bit for execution
    time.sleep(1)
    
    response = requests.get(f"{BASE_URL}/graph/state/{run_id}")
    print(f"Get state: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"Status: {data['status']}")
        print(f"Current node: {data.get('current_node', 'N/A')}")
        
        if data.get('current_state', {}).get('data'):
            state_data = data['current_state']['data']
            print(f"Functions found: {state_data.get('function_count', 0)}")
            print(f"Issues detected: {state_data.get('issue_count', 0)}")
        
        return True
    return False

def test_list_endpoints():
    """Test list endpoints."""
    print("\nTesting list endpoints...")
    
    # List workflows
    response = requests.get(f"{BASE_URL}/graph/list")
    print(f"List workflows: {response.status_code} - {response.json()}")
    
    # List runs
    response = requests.get(f"{BASE_URL}/graph/runs")
    print(f"List runs: {response.status_code} - {response.json()}")

def main():
    """Run all API tests."""
    print("=== API Testing Suite ===")
    
    try:
        # Test health
        if not test_health_endpoint():
            print("Health check failed!")
            return
        
        # Test workflow creation
        graph_id = test_create_workflow()
        if not graph_id:
            print("Workflow creation failed!")
            return
        
        # Test workflow execution
        run_id = test_run_workflow(graph_id)
        if not run_id:
            print("Workflow execution failed!")
            return
        
        # Test state retrieval
        if not test_get_workflow_state(run_id):
            print("State retrieval failed!")
            return
        
        # Test list endpoints
        test_list_endpoints()
        
        print("\n✅ All API tests passed!")
        
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to server. Make sure it's running on http://localhost:8000")
    except Exception as e:
        print(f"❌ Test failed with error: {e}")

if __name__ == "__main__":
    main()