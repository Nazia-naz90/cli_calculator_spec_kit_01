"""
Unit tests for CLI interface.
Following Test-Driven Development principle with comprehensive test cases.
"""

import pytest
import sys
from io import StringIO
from unittest.mock import patch
from calculator.ui.cli import CalculatorCLI


class TestCalculatorCLI:
    """Test cases for CalculatorCLI class."""
    
    def setup_method(self):
        """Set up the CLI for each test."""
        self.cli = CalculatorCLI()
    
    def test_parse_input_basic_operation(self):
        """Test parsing basic operations."""
        operand1, operator, operand2 = self.cli.parse_input("5 + 3")
        assert operand1 == "5"
        assert operator == "+"
        assert operand2 == "3"
    
    def test_parse_input_with_spaces(self):
        """Test parsing input with extra spaces."""
        operand1, operator, operand2 = self.cli.parse_input("  10  *  4  ")
        assert operand1 == "10"
        assert operator == "*"
        assert operand2 == "4"
    
    def test_parse_input_sqrt_operation(self):
        """Test parsing square root operation."""
        operand1, operator, operand2 = self.cli.parse_input("sqrt 25")
        assert operand1 == "25"
        assert operator == "sqrt"
        assert operand2 is None
    
    def test_parse_input_quit_command(self):
        """Test parsing quit command."""
        operand1, operator, operand2 = self.cli.parse_input("quit")
        assert operand1 is None
        assert operator == "quit"
        assert operand2 is None
        
        operand1, operator, operand2 = self.cli.parse_input("exit")
        assert operand1 is None
        assert operator == "quit"
        assert operand2 is None
        
        operand1, operator, operand2 = self.cli.parse_input("q")
        assert operand1 is None
        assert operator == "quit"
        assert operand2 is None
    
    def test_parse_input_help_command(self):
        """Test parsing help command."""
        operand1, operator, operand2 = self.cli.parse_input("help")
        assert operand1 is None
        assert operator == "help"
        assert operand2 is None
    
    def test_format_result_success(self):
        """Test formatting successful results."""
        from calculator.core.result import OperationResult
        
        # Integer result
        result = OperationResult(value=8)
        formatted = self.cli.format_result(result)
        assert formatted == "Result: 8"
        
        # Float result that is whole number
        result = OperationResult(value=8.0)
        formatted = self.cli.format_result(result)
        assert formatted == "Result: 8"
        
        # Decimal result
        result = OperationResult(value=8.5)
        formatted = self.cli.format_result(result)
        assert formatted == "Result: 8.5"
    
    def test_format_result_error(self):
        """Test formatting error results."""
        from calculator.core.result import OperationResult
        
        result = OperationResult(is_error=True, error_message="Division by zero")
        formatted = self.cli.format_result(result)
        assert formatted == "Error: Division by zero"
    
    def test_format_result_with_precision(self):
        """Test formatting results with precision issues."""
        from calculator.core.result import OperationResult
        
        result = OperationResult(value=8.33333333333333)
        formatted = self.cli.format_result(result)
        assert "Result: 8.333333333" in formatted  # Should be formatted reasonably