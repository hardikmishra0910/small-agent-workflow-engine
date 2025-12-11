"""
Advanced Code Review workflow with looping and conditional branching.
"""

from app.models.workflow import (
    WorkflowDefinition, NodeDefinition, NodeType, EdgeCondition
)


def create_advanced_code_review_workflow() -> WorkflowDefinition:
    """Create an advanced code review workflow with looping."""
    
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
            id="quality_loop",
            type=NodeType.LOOP,
            loop_condition_field="quality_score",
            loop_condition_operator=">=",
            loop_condition_value=80,
            max_iterations=3
        ),
        NodeDefinition(
            id="final_review",
            type=NodeType.CONDITION,
            condition_field="quality_score",
            condition_operator=">=",
            condition_value=70
        )
    ]
    
    # Complex edge routing with conditions
    edges = {
        "extract_functions": "check_complexity",
        "check_complexity": "detect_issues",
        "detect_issues": "suggest_improvements", 
        "suggest_improvements": "calculate_quality_score",
        "calculate_quality_score": "quality_loop",
        "quality_loop": [
            EdgeCondition(
                field="quality_score",
                operator=">=", 
                value=80,
                target_node="final_review"
            ),
            EdgeCondition(
                field="quality_score",
                operator="<",
                value=80,
                target_node="suggest_improvements"  # Loop back
            )
        ],
        "final_review": [
            EdgeCondition(
                field="quality_score",
                operator=">=",
                value=70,
                target_node="approved"
            ),
            EdgeCondition(
                field="quality_score",
                operator="<",
                value=70,
                target_node="needs_work"
            )
        ]
    }
    
    return WorkflowDefinition(
        nodes=nodes,
        edges=edges,
        start_node="extract_functions",
        end_nodes=["approved", "needs_work"]
    )


def get_complex_code_sample():
    """Get a complex code sample for testing advanced workflow."""
    return {
        "code": '''
def poorly_written_function():
    # TODO: This needs major refactoring
    x = 1
    y = 2
    z = 3
    print("Debug info")
    print("More debug")
    print("Even more debug")
    result = []
    for i in range(100):
        for j in range(100):
            for k in range(100):
                if i > j and j > k:
                    temp = x * i + y * j + z * k
                    if temp > 1000:
                        result.append(temp)
                    else:
                        result.append(temp * 2)
                elif i < j:
                    result.append(i + j + k)
                else:
                    result.append(i - j - k)
    return result

def another_bad_function(a, b, c, d, e, f, g, h, i, j, k, l, m, n, o, p):
    # TODO: Too many parameters
    print("Starting function")
    total = 0
    for x in range(a):
        total += x
    print(f"Total so far: {total}")
    return total
''',
        "filename": "bad_code.py",
        "author": "developer"
    }