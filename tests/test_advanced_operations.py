"""
Unit tests for advanced calculator operations.
Following Test-Driven Development principle with comprehensive test cases.
"""

import pytest
from calculator.core.operations import power, square_root, percentage, Calculator
from calculator.core.result import OperationResult


class TestPower:
    """Test cases for power/exponentiation function."""
    
    def test_power_positive_integers(self):
        """Test power with positive integers."""
        result = power(2, 3)
        assert result.value == 8.0
        assert result.is_error is False
        assert result.error_message is None
    
    def test_power_with_zero_exponent(self):
        """Test power with zero exponent."""
        result = power(5, 0)
        assert result.value == 1.0  # Any number to the power of 0 is 1
        assert result.is_error is False
    
    def test_power_with_negative_base(self):
        """Test power with negative base and integer exponent."""
        result = power(-2, 3)
        assert result.value == -8.0
        assert result.is_error is False
    
    def test_power_with_fractional_exponent(self):
        """Test power with fractional exponent (should calculate roots)."""
        result = power(9, 0.5)  # Square root of 9
        assert abs(result.value - 3.0) < 0.0001  # Account for floating point precision
        assert result.is_error is False
    
    def test_power_with_negative_base_fractional_exponent_error(self):
        """Test power with negative base and fractional exponent (should error)."""
        result = power(-4, 0.5)  # Square root of -4 should fail
        assert result.is_error is True
        assert "complex number" in result.error_message
    
    def test_power_overflow(self):
        """Test power with numbers that cause overflow."""
        result = power(10, 1000)
        assert result.is_error is True
        assert "overflow" in result.error_message.lower()


class TestSquareRoot:
    """Test cases for square root function."""
    
    def test_square_root_positive_number(self):
        """Test square root with positive number."""
        result = square_root(9)
        assert result.value == 3.0
        assert result.is_error is False
    
    def test_square_root_perfect_square(self):
        """Test square root with perfect square."""
        result = square_root(16)
        assert result.value == 4.0
        assert result.is_error is False
    
    def test_square_root_decimal(self):
        """Test square root with decimal."""
        result = square_root(2.25)  # sqrt(2.25) = 1.5
        assert abs(result.value - 1.5) < 0.0001
        assert result.is_error is False
    
    def test_square_root_of_zero(self):
        """Test square root of zero."""
        result = square_root(0)
        assert result.value == 0.0
        assert result.is_error is False
    
    def test_square_root_negative_number_error(self):
        """Test square root with negative number (should error)."""
        result = square_root(-4)
        assert result.is_error is True
        assert "negative number" in result.error_message


class TestPercentage:
    """Test cases for percentage calculation."""
    
    def test_percentage_calculation(self):
        """Test basic percentage calculation."""
        result = percentage(100, 25)  # 25% of 100
        assert result.value == 25.0
        assert result.is_error is False
    
    def test_percentage_with_decimals(self):
        """Test percentage calculation with decimals."""
        result = percentage(50.5, 20)  # 20% of 50.5
        assert result.value == 10.1
        assert result.is_error is False
    
    def test_percentage_zero_percent(self):
        """Test percentage with 0 percent."""
        result = percentage(100, 0)  # 0% of 100
        assert result.value == 0.0
        assert result.is_error is False
    
    def test_percentage_greater_than_100(self):
        """Test percentage greater than 100%."""
        result = percentage(50, 200)  # 200% of 50
        assert result.value == 100.0
        assert result.is_error is False


class TestCalculatorAdvancedOperations:
    """Test cases for Calculator class with advanced operations."""
    
    def test_calculator_power_operation(self):
        """Test calculator with power operation."""
        calc = Calculator()
        result = calc.calculate(2, '^', 3)
        assert result.value == 8.0
        assert result.is_error is False
    
    def test_calculator_power_alternative_operator(self):
        """Test calculator with alternative power operator (**)."""
        calc = Calculator()
        result = calc.calculate(3, '**', 2)
        assert result.value == 9.0
        assert result.is_error is False
    
    def test_calculator_square_root_operation(self):
        """Test calculator with square root operation."""
        calc = Calculator()
        result = calc.calculate(16, 'sqrt')
        assert result.value == 4.0
        assert result.is_error is False
    
    def test_calculator_percentage_operation(self):
        """Test calculator with percentage operation."""
        calc = Calculator()
        result = calc.calculate(200, '%', 15)  # 15% of 200
        assert result.value == 30.0
        assert result.is_error is False
    
    def test_calculator_unsupported_advanced_operator(self):
        """Test calculator with unsupported advanced operator."""
        calc = Calculator()
        result = calc.calculate(5, '&', 3)
        assert result.is_error is True
        assert "Invalid operator" in result.error_message
    
    def test_calculator_power_error_cases(self):
        """Test calculator power operation error cases."""
        calc = Calculator()
        result = calc.calculate(-4, '^', 0.5)  # sqrt of negative number
        assert result.is_error is True
        assert "complex number" in result.error_message