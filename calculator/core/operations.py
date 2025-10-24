"""
Calculator operations (add, subtract, multiply, divide, power, sqrt, percentage).
Following Python Language Standards with proper type hints and docstrings.
"""

import math
from decimal import Decimal
from typing import Union
from .result import OperationResult
from ..errors import DivisionByZeroError, OperationError, ValidationError
from ..utils.validators import validate_input


def add(operand1: Union[int, float, Decimal], operand2: Union[int, float, Decimal]) -> OperationResult:
    """
    Performs addition of two numbers.
    
    Args:
        operand1: First number in the operation
        operand2: Second number in the operation
        
    Returns:
        OperationResult containing the sum or an error
    """
    try:
        result = float(operand1) + float(operand2)
        return OperationResult(value=result)
    except Exception as e:
        return OperationResult(is_error=True, error_message=f"Error in addition: {str(e)}")


def subtract(operand1: Union[int, float, Decimal], operand2: Union[int, float, Decimal]) -> OperationResult:
    """
    Performs subtraction of two numbers.
    
    Args:
        operand1: First number in the operation
        operand2: Second number to subtract from the first
        
    Returns:
        OperationResult containing the difference or an error
    """
    try:
        result = float(operand1) - float(operand2)
        return OperationResult(value=result)
    except Exception as e:
        return OperationResult(is_error=True, error_message=f"Error in subtraction: {str(e)}")


def multiply(operand1: Union[int, float, Decimal], operand2: Union[int, float, Decimal]) -> OperationResult:
    """
    Performs multiplication of two numbers.
    
    Args:
        operand1: First number in the operation
        operand2: Second number in the operation
        
    Returns:
        OperationResult containing the product or an error
    """
    try:
        result = float(operand1) * float(operand2)
        return OperationResult(value=result)
    except Exception as e:
        return OperationResult(is_error=True, error_message=f"Error in multiplication: {str(e)}")


def divide(operand1: Union[int, float, Decimal], operand2: Union[int, float, Decimal]) -> OperationResult:
    """
    Performs division of two numbers.
    
    Args:
        operand1: Number to be divided (dividend)
        operand2: Number to divide by (divisor)
        
    Returns:
        OperationResult containing the quotient or an error
        
    Raises:
        DivisionByZeroError: If operand2 is zero
    """
    try:
        if float(operand2) == 0:
            raise DivisionByZeroError("Cannot divide by zero")
        result = float(operand1) / float(operand2)
        return OperationResult(value=result)
    except DivisionByZeroError:
        return OperationResult(is_error=True, error_message="Cannot divide by zero")
    except Exception as e:
        return OperationResult(is_error=True, error_message=f"Error in division: {str(e)}")


def power(operand1: Union[int, float, Decimal], operand2: Union[int, float, Decimal]) -> OperationResult:
    """
    Performs exponentiation (power) of two numbers.
    
    Args:
        operand1: Base number
        operand2: Exponent
        
    Returns:
        OperationResult containing the power result or an error
    """
    try:
        base = float(operand1)
        exponent = float(operand2)
        
        # Check for cases that would result in complex numbers
        if base < 0 and not float(exponent).is_integer():
            return OperationResult(is_error=True, error_message="Cannot raise negative number to fractional power (would result in complex number)")
        
        result = math.pow(base, exponent)
        return OperationResult(value=result)
    except OverflowError:
        return OperationResult(is_error=True, error_message="Result is too large (overflow)")
    except Exception as e:
        return OperationResult(is_error=True, error_message=f"Error in power operation: {str(e)}")


def square_root(operand: Union[int, float, Decimal]) -> OperationResult:
    """
    Performs square root of a number.
    
    Args:
        operand: Number to take square root of
        
    Returns:
        OperationResult containing the square root or an error
    """
    try:
        value = float(operand)
        
        if value < 0:
            return OperationResult(is_error=True, error_message="Cannot take square root of negative number")
        
        result = math.sqrt(value)
        return OperationResult(value=result)
    except Exception as e:
        return OperationResult(is_error=True, error_message=f"Error in square root operation: {str(e)}")


def percentage(operand1: Union[int, float, Decimal], operand2: Union[int, float, Decimal]) -> OperationResult:
    """
    Calculates percentage: (operand1 * operand2) / 100.
    
    Args:
        operand1: First number
        operand2: Second number (percentage value)
        
    Returns:
        OperationResult containing the percentage result or an error
    """
    try:
        result = (float(operand1) * float(operand2)) / 100
        return OperationResult(value=result)
    except Exception as e:
        return OperationResult(is_error=True, error_message=f"Error in percentage calculation: {str(e)}")


class Calculator:
    """
    Core calculator class that performs operations with proper error handling
    as required by the constitution.
    """
    
    def __init__(self):
        """Initialize the calculator."""
        pass
        
    def calculate(self, operand1: Union[int, float, str], 
                  operator: str, operand2: Union[int, float, str] = None) -> OperationResult:
        """
        Performs a calculation based on the specified operator.
        
        Args:
            operand1: First operand (can be numeric string, int or float)
            operator: Operation to perform (+, -, *, /, ^, sqrt, %)
            operand2: Second operand (can be numeric string, int or float), 
                     not required for single operand operations like sqrt
            
        Returns:
            OperationResult containing the result or an error
        """
        try:
            # For single operand operations
            if operator == 'sqrt':
                # For square root, only operand1 is used
                op1 = float(operand1)
                return square_root(op1)
            else:
                # Validate the inputs for two-operand operations
                validate_input(operand1, operator, operand2)
                
                # Convert operands to float for calculation
                op1 = float(operand1)
                op2 = float(operand2)
                
                if operator == '+':
                    return add(op1, op2)
                elif operator == '-':
                    return subtract(op1, op2)
                elif operator == '*':
                    return multiply(op1, op2)
                elif operator == '/':
                    return divide(op1, op2)
                elif operator == '^' or operator == '**':
                    return power(op1, op2)
                elif operator == '%':
                    return percentage(op1, op2)
                else:
                    return OperationResult(is_error=True, error_message=f"Unsupported operator: {operator}")
        except ValidationError as e:
            return OperationResult(is_error=True, error_message=str(e))
        except ValueError:
            return OperationResult(is_error=True, error_message="Invalid number format")
        except Exception as e:
            return OperationResult(is_error=True, error_message=f"Calculation error: {str(e)}")