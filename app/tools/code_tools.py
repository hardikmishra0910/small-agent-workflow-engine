"""
Code analysis tools for the code review workflow.
"""

import re
from typing import Dict, Any, List
from app.models.state import WorkflowState


def extract_functions(state: WorkflowState, **kwargs) -> Dict[str, Any]:
    """Extract functions from code."""
    code = state.get("code", "")
    
    # Simple regex to find function definitions
    function_pattern = r'def\s+(\w+)\s*\([^)]*\):'
    functions = re.findall(function_pattern, code)
    
    # Count lines for each function (simplified)
    function_details = []
    for func_name in functions:
        # Simple line count estimation
        func_pattern = rf'def\s+{func_name}\s*\([^)]*\):(.*?)(?=def\s+\w+|$)'
        match = re.search(func_pattern, code, re.DOTALL)
        lines = len(match.group(1).split('\n')) if match else 0
        
        function_details.append({
            "name": func_name,
            "lines": lines,
            "complexity": min(lines // 5, 10)  # Simple complexity metric
        })
    
    return {
        "functions": function_details,
        "function_count": len(functions)
    }


def check_complexity(state: WorkflowState, **kwargs) -> Dict[str, Any]:
    """Check code complexity."""
    functions = state.get("functions", [])
    
    high_complexity = []
    total_complexity = 0
    
    for func in functions:
        complexity = func.get("complexity", 0)
        total_complexity += complexity
        
        if complexity > 5:  # Threshold for high complexity
            high_complexity.append(func["name"])
    
    avg_complexity = total_complexity / len(functions) if functions else 0
    
    return {
        "high_complexity_functions": high_complexity,
        "average_complexity": avg_complexity,
        "complexity_issues": len(high_complexity)
    }


def detect_issues(state: WorkflowState, **kwargs) -> Dict[str, Any]:
    """Detect basic code issues."""
    code = state.get("code", "")
    issues = []
    
    # Check for common issues
    if "TODO" in code:
        issues.append("Contains TODO comments")
    
    if "print(" in code:
        issues.append("Contains print statements")
    
    if len(code.split('\n')) > 100:
        issues.append("File is too long (>100 lines)")
    
    # Check for long lines
    long_lines = [i+1 for i, line in enumerate(code.split('\n')) if len(line) > 80]
    if long_lines:
        issues.append(f"Long lines found: {long_lines[:5]}")  # Show first 5
    
    return {
        "issues": issues,
        "issue_count": len(issues)
    }

def suggest_improvements(state: WorkflowState, **kwargs) -> Dict[str, Any]:
    """Suggest code improvements."""
    issues = state.get("issues", [])
    high_complexity = state.get("high_complexity_functions", [])
    
    suggestions = []
    
    if "Contains TODO comments" in issues:
        suggestions.append("Complete or remove TODO comments")
    
    if "Contains print statements" in issues:
        suggestions.append("Replace print statements with proper logging")
    
    if "File is too long" in str(issues):
        suggestions.append("Consider breaking the file into smaller modules")
    
    if high_complexity:
        suggestions.append(f"Refactor complex functions: {', '.join(high_complexity[:3])}")
    
    if not suggestions:
        suggestions.append("Code looks good! No major improvements needed.")
    
    return {
        "suggestions": suggestions,
        "suggestion_count": len(suggestions)
    }


def calculate_quality_score(state: WorkflowState, **kwargs) -> Dict[str, Any]:
    """Calculate overall code quality score."""
    issue_count = state.get("issue_count", 0)
    complexity_issues = state.get("complexity_issues", 0)
    function_count = state.get("function_count", 1)
    
    # Simple scoring algorithm
    base_score = 100
    score = base_score - (issue_count * 10) - (complexity_issues * 15)
    
    # Normalize based on function count
    if function_count > 0:
        score = max(0, min(100, score))
    
    return {
        "quality_score": score,
        "quality_grade": "A" if score >= 90 else "B" if score >= 70 else "C" if score >= 50 else "D"
    }


def register_code_tools(registry):
    """Register all code analysis tools."""
    registry.register("extract_functions", extract_functions)
    registry.register("check_complexity", check_complexity)
    registry.register("detect_issues", detect_issues)
    registry.register("suggest_improvements", suggest_improvements)
    registry.register("calculate_quality_score", calculate_quality_score)