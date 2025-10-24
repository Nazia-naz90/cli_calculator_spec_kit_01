"""
Unit tests for calculator operations.
Following Test-Driven Development principle with comprehensive test cases.
"""

import pytest
from calculator.core.operations import add, subtract, multiply, divide, Calculator
from calculator.core.result import OperationResult


class TestAddition:
    """Test cases for addition function."""
    
    def test_add_positive_numbers(self):
        """Test addition of positive numbers."""
        result = add(5, 3)
        assert result.value == 8
        assert result.is_error is False
        assert result.error_message is None
    
    def test_add_negative_numbers(self):
        """Test addition of negative numbers."""
        result = add(-5, -3)
        assert result.value == -8
        assert result.is_error is False
        assert result.error_message is None
    
    def test_add_zero(self):
        """Test addition with zero."""
        result = add(5, 0)
        assert result.value == 5
        assert result.is_error is False
        assert result.error_message is None
    
    def test_add_decimals(self):
        """Test addition of decimal numbers."""
        result = add(5.5, 3.3)
        assert abs(result.value - 8.8) < 0.0001  # Account for floating point precision
        assert result.is_error is False
        assert result.error_message is None
    
    def test_add_negative_positive(self):
        """Test addition of negative and positive numbers."""
        result = add(-5, 3)
        assert result.value == -2
        assert result.is_error is False
        assert result.error_message is None


class TestSubtraction:
    """Test cases for subtraction function."""
    
    def test_subtract_positive_numbers(self):
        """Test subtraction of positive numbers."""
        result = subtract(10, 4)
        assert result.value == 6
        assert result.is_error is False
        assert result.error_message is None
    
    def test_subtract_negative_numbers(self):
        """Test subtraction of negative numbers."""
        result = subtract(-10, -4)
        assert result.value == -6
        assert result.is_error is False
        assert result.error_message is None
    
    def test_subtract_zero(self):
        """Test subtraction with zero."""
        result = subtract(5, 0)
        assert result.value == 5
        assert result.is_error is False
        assert result.error_message is None
    
    def test_subtract_decimals(self):
        """Test subtraction of decimal numbers."""
        result = subtract(5.5, 3.3)
        assert abs(result.value - 2.2) < 0.0001  # Account for floating point precision
        assert result.is_error is False
        assert result.error_message is None


class TestMultiplication:
    """Test cases for multiplication function."""
    
    def test_multiply_positive_numbers(self):
        """Test multiplication of positive numbers."""
        result = multiply(5, 3)
        assert result.value == 15
        assert result.is_error is False
        assert result.error_message is None
    
    def test_multiply_negative_numbers(self):
        """Test multiplication with negative numbers."""
        result = multiply(-5, 3)
        assert result.value == -15
        assert result.is_error is False
        assert result.error_message is None
    
    def test_multiply_by_zero(self):
        """Test multiplication by zero."""
        result = multiply(5, 0)
        assert result.value == 0
        assert result.is_error is False
        assert result.error_message is None
    
    def test_multiply_decimals(self):
        """Test multiplication of decimal numbers."""
        result = multiply(2.5, 4.0)
        assert result.value == 10.0
        assert result.is_error is False
        assert result.error_message is None


class TestDivision:
    """Test cases for division function."""
    
    def test_divide_positive_numbers(self):
        """Test division of positive numbers."""
        result = divide(10, 2)
        assert result.value == 5
        assert result.is_error is False
        assert result.error_message is None
    
    def test_divide_negative_numbers(self):
        """Test division with negative numbers."""
        result = divide(-10, 2)
        assert result.value == -5
        assert result.is_error is False
        assert result.error_message is None
    
    def test_divide_decimals(self):
        """Test division of decimal numbers."""
        result = divide(5.5, 2.0)
        assert result.value == 2.75
        assert result.is_error is False
        assert result.error_message is None
    
    def test_divide_by_zero_raises_error(self):
        """Test that division by zero raises appropriate error."""
        result = divide(5, 0)
        assert result.is_error is True
        assert result.value is None
        assert "Cannot divide by zero" in result.error_message


class TestCalculator:
    """Test cases for Calculator class."""
    
    def test_calculator_with_all_operations(self):
        """Test calculator with all basic operations."""
        calc = Calculator()
        
        # Test addition
        result = calc.calculate(5, '+', 3)
        assert result.value == 8
        
        # Test subtraction
        result = calc.calculate(10, '-', 4)
        assert result.value == 6
        
        # Test multiplication
        result = calc.calculate(5, '*', 3)
        assert result.value == 15
        
        # Test division
        result = calc.calculate(10, '/', 2)
        assert result.value == 5.0
    
    def test_calculator_with_unsupported_operator(self):
        """Test calculator with unsupported operator."""
        calc = Calculator()
        result = calc.calculate(5, '&', 3)  # Using & as an invalid operator
        assert result.is_error is True
        assert "Invalid operator" in result.error_message