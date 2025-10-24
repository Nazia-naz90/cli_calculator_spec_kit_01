"""
Unit tests for error handling.
Following Test-Driven Development principle with comprehensive test cases for error scenarios.
"""

import pytest
from calculator.core.operations import divide
from calculator.errors import DivisionByZeroError


class TestErrorHandling:
    """Test cases for error handling scenarios."""
    
    def test_division_by_zero_error_message(self):
        """Test that division by zero returns proper error message."""
        result = divide(5, 0)
        assert result.is_error is True
        assert result.value is None
        assert "Cannot divide by zero" in result.error_message
    
    def test_division_by_zero_multiple_times(self):
        """Test multiple division by zero scenarios."""
        result1 = divide(10, 0)
        result2 = divide(-5, 0)
        result3 = divide(0, 0)
        
        assert all(result.is_error for result in [result1, result2, result3])
        assert all("Cannot divide by zero" in result.error_message for result in [result1, result2, result3])
    
    def test_large_number_division(self):
        """Test division with very large numbers."""
        large_num = 10**10
        result = divide(large_num, 2)
        assert result.value == large_num / 2
        assert result.is_error is False
    
    def test_precision_with_very_small_numbers(self):
        """Test operations with very small numbers."""
        small_num = 1e-10
        result = divide(small_num, 2)
        assert abs(result.value - small_num / 2) < 1e-15  # High precision check
        assert result.is_error is False