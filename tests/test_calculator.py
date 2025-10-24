"""
Unit tests for Calculator class with validation.
Following Test-Driven Development principle with comprehensive test cases.
"""

import pytest
from calculator.core.operations import Calculator
from calculator.core.result import OperationResult


class TestCalculatorWithValidation:
    """Test cases for Calculator class with validation."""
    
    def test_calculator_with_valid_string_inputs(self):
        """Test calculator with valid string inputs."""
        calc = Calculator()
        
        result = calc.calculate("5", "+", "3")
        assert result.value == 8.0
        assert not result.is_error
        
        result = calc.calculate("10.5", "-", "4.2")
        assert result.value == 6.3
        assert not result.is_error
    
    def test_calculator_with_invalid_operand1(self):
        """Test calculator with invalid first operand."""
        calc = Calculator()
        result = calc.calculate("hello", "+", "3")
        assert result.is_error
        assert "Invalid operand1" in result.error_message
    
    def test_calculator_with_invalid_operand2(self):
        """Test calculator with invalid second operand."""
        calc = Calculator()
        result = calc.calculate("5", "+", "world")
        assert result.is_error
        assert "Invalid operand2" in result.error_message
    
    def test_calculator_with_invalid_operator(self):
        """Test calculator with invalid operator."""
        calc = Calculator()
        result = calc.calculate("5", "&", "3")  # Using & as an invalid operator
        assert result.is_error
        assert "Invalid operator" in result.error_message
    
    def test_calculator_with_multiple_invalid_inputs(self):
        """Test calculator with multiple invalid inputs."""
        calc = Calculator()
        result = calc.calculate("hello", "&", "world")  # Using & as an invalid operator
        assert result.is_error
        error_msg = result.error_message
        assert "Invalid operand1" in error_msg
        assert "Invalid operator" in error_msg
        assert "Invalid operand2" in error_msg
    
    def test_calculator_with_division_by_zero_after_validation(self):
        """Test calculator with division by zero after validation passes."""
        calc = Calculator()
        result = calc.calculate("5", "/", "0")
        assert result.is_error
        assert "Cannot divide by zero" in result.error_message
    
    def test_calculator_error_handling_for_non_numeric_conversion(self):
        """Test calculator with inputs that can't be converted to numbers."""
        calc = Calculator()
        result = calc.calculate("hello", "+", "world")
        assert result.is_error
        assert "Invalid operand1" in result.error_message