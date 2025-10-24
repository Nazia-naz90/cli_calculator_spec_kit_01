"""
Input validation functions for the calculator.
Following Python Language Standards with type hints and docstrings.
"""

from typing import Any, Union
from ..errors import ValidationError


def is_numeric(value: Any) -> bool:
    """
    Check if a value is numeric (int, float, or can be converted to numeric).
    
    Args:
        value: Value to check for numeric properties
        
    Returns:
        True if the value is numeric, False otherwise
    """
    if isinstance(value, (int, float)):
        return True
    
    try:
        float(value)
        return True
    except (TypeError, ValueError):
        return False


def is_valid_operator(operator: str) -> bool:
    """
    Check if an operator is valid for calculator operations.
    
    Args:
        operator: String representing the operator to validate
        
    Returns:
        True if the operator is valid, False otherwise
    """
    valid_operators = {'+', '-', '*', '/', '^', '**', '%'}
    return isinstance(operator, str) and operator in valid_operators


def validate_input(operand1: Any, operator: str, operand2: Any) -> bool:
    """
    Validate the inputs for a calculator operation.
    
    Args:
        operand1: First operand
        operator: Operation to perform
        operand2: Second operand
        
    Returns:
        True if all inputs are valid, False otherwise
        
    Raises:
        ValidationError: If any input is invalid
    """
    errors = []
    
    # Validate operands
    if not is_numeric(operand1):
        errors.append(f"Invalid operand1: '{operand1}' is not a number")
    
    if not is_numeric(operand2):
        errors.append(f"Invalid operand2: '{operand2}' is not a number")
    
    # Validate operator
    if not is_valid_operator(operator):
        errors.append(f"Invalid operator: '{operator}' is not supported")
    
    if errors:
        raise ValidationError("Validation failed: " + "; ".join(errors))
    
    return True