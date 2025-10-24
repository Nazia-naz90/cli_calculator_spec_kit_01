"""
Custom exception classes for calculator errors.
Following Python Language Standards with proper docstrings.
"""

class CalculatorError(Exception):
    """Base exception class for calculator errors."""
    pass


class DivisionByZeroError(CalculatorError):
    """Raised when attempting to divide by zero."""
    pass


class InvalidInputError(CalculatorError):
    """Raised when invalid input is provided to the calculator."""
    pass


class OperationError(CalculatorError):
    """Raised when an operation cannot be performed."""
    pass


class ValidationError(CalculatorError):
    """Raised when input validation fails."""
    pass