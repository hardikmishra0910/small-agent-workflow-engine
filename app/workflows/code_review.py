"""
Code Review Mini-Agent workflow implementation.
"""

from app.models.workflow import (
    WorkflowDefinition, NodeDefinition, NodeType, EdgeCondition
)


def create_code_review_workflow() -> WorkflowDefinition:
    """Create the code review workflow definition."""
    
    nodes = [
        NodeDefinition(
            id="extract_functions",
            type=NodeType.FUNCTION,
            tool_name="extract_functions"
        ),
        NodeDefinition(
            id="check_complexity",
            type=NodeType.FUNCTION,
            tool_name="check_complexity"
        ),
        NodeDefinition(
            id="detect_issues",
            type=NodeType.FUNCTION,
            tool_name="detect_issues"
        ),
        NodeDefinition(
            id="suggest_improvements",
            type=NodeType.FUNCTION,
            tool_name="suggest_improvements"
        ),
        NodeDefinition(
            id="calculate_quality_score",
            type=NodeType.FUNCTION,
            tool_name="calculate_quality_score"
        ),
        NodeDefinition(
            id="quality_check",
            type=NodeType.CONDITION,
            condition_field="quality_score",
            condition_operator=">=",
            condition_value=70
        )
    ]
    
    # Define edges with conditional routing
    edges = {
        "extract_functions": "check_complexity",
        "check_complexity": "detect_issues", 
        "detect_issues": "suggest_improvements",
        "suggest_improvements": "calculate_quality_score",
        "calculate_quality_score": "quality_check",
        "quality_check": [
            EdgeCondition(
                field="quality_score",
                operator=">=",
                value=70,
                target_node="end"
            ),
            EdgeCondition(
                field="quality_score", 
                operator="<",
                value=70,
                target_node="suggest_improvements"  # Loop back for improvement
            )
        ]
    }
    
    return WorkflowDefinition(
        nodes=nodes,
        edges=edges,
        start_node="extract_functions",
        end_nodes=["end"]
    )


# Example usage data
SAMPLE_CODE = '''
def calculate_fibonacci(n):
    # TODO: Optimize this function
    if n <= 1:
        return n
    else:
        return calculate_fibonacci(n-1) + calculate_fibonacci(n-2)

def process_data(data_list):
    result = []
    for item in data_list:
        if item > 0:
            processed = item * 2 + 1
            print(f"Processing: {processed}")  # Debug print
            result.append(processed)
        else:
            print("Skipping negative value")
    return result

def very_long_function_with_many_parameters_and_complex_logic(param1, param2, param3, param4, param5):
    # This function is intentionally complex and long
    temp_result = []
    for i in range(len(param1)):
        if param1[i] > param2:
            for j in range(len(param3)):
                if param3[j] < param4:
                    temp_value = param1[i] * param3[j] + param5
                    if temp_value > 100:
                        temp_result.append(temp_value)
                    else:
                        temp_result.append(temp_value * 2)
                else:
                    temp_result.append(param1[i] + param3[j])
        else:
            temp_result.append(param1[i])
    return temp_result
'''

def get_sample_initial_state():
    """Get sample initial state for testing the workflow."""
    return {
        "code": SAMPLE_CODE,
        "filename": "sample_code.py",
        "author": "test_user"
    }