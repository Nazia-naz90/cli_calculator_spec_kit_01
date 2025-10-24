"""
Data class representing the result of calculations with proper type hints following Python standards.
"""

from typing import Union, Optional
from dataclasses import dataclass


@dataclass
class OperationResult:
    """
    Represents the result of a calculator operation.
    
    Attributes:
        value: The numeric result of an operation
        is_error: Indicates if the operation resulted in an error
        error_message: Description of error if applicable
    """
    value: Optional[Union[int, float]] = None
    is_error: bool = False
    error_message: Optional[str] = None