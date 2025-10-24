"""
Tests to specifically trigger exception handling code paths.
"""

from unittest.mock import patch
from calculator.core.operations import add, subtract, multiply, divide


class TestFullCoverage:
    """Tests to achieve full coverage by triggering exception paths."""
    
    def test_addition_exception_path(self):
        """Test the exception handling path in addition function."""
        # Mock the float conversion or arithmetic to raise an exception
        with patch('calculator.core.operations.float', side_effect=Exception("Test exception")):
            result = add("5", "3")
            assert result.is_error
            assert "Error in addition" in result.error_message
    
    def test_subtraction_exception_path(self):
        """Test the exception handling path in subtraction function."""
        with patch('calculator.core.operations.float', side_effect=Exception("Test exception")):
            result = subtract("5", "3")
            assert result.is_error
            assert "Error in subtraction" in result.error_message
    
    def test_multiplication_exception_path(self):
        """Test the exception handling path in multiplication function."""
        with patch('calculator.core.operations.float', side_effect=Exception("Test exception")):
            result = multiply("5", "3")
            assert result.is_error
            assert "Error in multiplication" in result.error_message
    
    def test_division_exception_path(self):
        """Test the exception handling path in division function."""
        with patch('calculator.core.operations.float', side_effect=Exception("Test exception")):
            result = divide("5", "3")
            assert result.is_error
            assert "Error in division" in result.error_message
    
    def test_division_by_zero_edge_case(self):
        """Test division by zero in a different way."""
        # The normal case is already covered, but let's make sure float(operand2) == 0 condition is covered
        result = divide(5, 0)
        assert result.is_error
        assert "Cannot divide by zero" in result.error_message