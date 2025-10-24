"""
Unit tests for validation functions.
Following Test-Driven Development principle with comprehensive test cases.
"""

import pytest
from calculator.utils.validators import is_numeric, is_valid_operator, validate_input
from calculator.errors import ValidationError


class TestIsNumeric:
    """Test cases for the is_numeric function."""
    
    def test_is_numeric_with_int(self):
        """Test is_numeric with integer values."""
        assert is_numeric(5) is True
        assert is_numeric(-3) is True
        assert is_numeric(0) is True
    
    def test_is_numeric_with_float(self):
        """Test is_numeric with float values."""
        assert is_numeric(5.5) is True
        assert is_numeric(-3.2) is True
        assert is_numeric(0.0) is True
    
    def test_is_numeric_with_string_numbers(self):
        """Test is_numeric with string representations of numbers."""
        assert is_numeric("5") is True
        assert is_numeric("-3") is True
        assert is_numeric("5.5") is True
        assert is_numeric("0") is True
    
    def test_is_numeric_with_non_numeric(self):
        """Test is_numeric with non-numeric values."""
        assert is_numeric("hello") is False
        assert is_numeric("5.5.5") is False
        assert is_numeric(None) is False
        assert is_numeric([1, 2, 3]) is False
        assert is_numeric({"a": 1}) is False
        assert is_numeric("abc") is False


class TestIsValidOperator:
    """Test cases for the is_valid_operator function."""
    
    def test_is_valid_operator_with_valid_operators(self):
        """Test is_valid_operator with valid operators."""
        assert is_valid_operator("+") is True
        assert is_valid_operator("-") is True
        assert is_valid_operator("*") is True
        assert is_valid_operator("/") is True
    
    def test_is_valid_operator_with_invalid_operators(self):
        """Test is_valid_operator with invalid operators."""
        assert is_valid_operator("&") is False  # Using & as an invalid operator
        assert is_valid_operator("add") is False
        assert is_valid_operator("") is False
        assert is_valid_operator(None) is False
        assert is_valid_operator(5) is False


class TestValidateInput:
    """Test cases for the validate_input function."""
    
    def test_validate_input_with_valid_inputs(self):
        """Test validate_input with valid inputs."""
        # This should not raise any exceptions
        assert validate_input(5, "+", 3) is True
        assert validate_input("10", "-", "4") is True
        assert validate_input(5.5, "*", 2.2) is True
        assert validate_input(-5, "/", 2) is True
    
    def test_validate_input_with_invalid_operand1(self):
        """Test validate_input with invalid first operand."""
        with pytest.raises(ValidationError) as exc_info:
            validate_input("hello", "+", 3)
        assert "Invalid operand1" in str(exc_info.value)
    
    def test_validate_input_with_invalid_operand2(self):
        """Test validate_input with invalid second operand."""
        with pytest.raises(ValidationError) as exc_info:
            validate_input(5, "+", "world")
        assert "Invalid operand2" in str(exc_info.value)
    
    def test_validate_input_with_invalid_operator(self):
        """Test validate_input with invalid operator."""
        with pytest.raises(ValidationError) as exc_info:
            validate_input(5, "&", 3)  # Using & as an invalid operator
        assert "Invalid operator" in str(exc_info.value)
    
    def test_validate_input_with_multiple_invalid_inputs(self):
        """Test validate_input with multiple invalid inputs."""
        with pytest.raises(ValidationError) as exc_info:
            validate_input("hello", "&", "world")  # Using & as an invalid operator
        error_msg = str(exc_info.value)
        assert "Invalid operand1" in error_msg
        assert "Invalid operator" in error_msg
        assert "Invalid operand2" in error_msg