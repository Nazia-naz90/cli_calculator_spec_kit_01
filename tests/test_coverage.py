"""
Additional tests to improve coverage in low-coverage areas.
"""

import sys
from unittest.mock import patch
from io import StringIO
from calculator.ui.cli import CalculatorCLI
from calculator.core.operations import Calculator


class TestCoverageImprovement:
    """Tests to improve coverage in low-coverage areas."""
    
    def test_cli_interactive_mode(self):
        """Test the interactive mode of the CLI."""
        cli = CalculatorCLI()
        
        # Simulate a simple interaction by patching input() and print()
        inputs = ["2 + 3", "quit"]
        
        def mock_input(prompt):
            return inputs.pop(0) if inputs else "quit"
        
        captured_output = StringIO()
        
        with patch('builtins.input', side_effect=mock_input):
            with patch('sys.stdout', captured_output):
                try:
                    cli.run_interactive()
                except IndexError:
                    # Expected when we run out of mock inputs
                    pass
        
        output = captured_output.getvalue()
        # Should have processed the "2 + 3" calculation
        assert "Result: 5" in output or "Result: 5.0" in output
    
    def test_cli_interactive_with_keyboard_interrupt(self):
        """Test CLI handling of keyboard interrupt."""
        cli = CalculatorCLI()
        
        captured_output = StringIO()
        
        with patch('builtins.input', side_effect=KeyboardInterrupt):
            with patch('sys.stdout', captured_output):
                cli.run_interactive()
        
        output = captured_output.getvalue()
        assert "Goodbye!" in output
    
    def test_cli_interactive_with_eof_error(self):
        """Test CLI handling of EOF error."""
        cli = CalculatorCLI()
        
        captured_output = StringIO()
        
        with patch('builtins.input', side_effect=EOFError):
            with patch('sys.stdout', captured_output):
                cli.run_interactive()
        
        output = captured_output.getvalue()
        assert "Goodbye!" in output
    
    def test_calculator_with_edge_case_operations(self):
        """Test calculator with edge case operations to cover more branches."""
        calc = Calculator()
        
        # Test power with fractional exponent on negative base (should error)
        result = calc.calculate(-4, '^', 0.5)
        assert result.is_error
        assert "complex number" in result.error_message
        
        # Test power with overflow
        result = calc.calculate(10, '^', 1000)
        assert result.is_error
        assert "overflow" in result.error_message.lower()
        
        # Test square root of negative number
        result = calc.calculate(-4, 'sqrt')
        assert result.is_error
        assert "negative number" in result.error_message
    
    def test_cli_format_result_various_cases(self):
        """Test CLI result formatting with various numeric cases."""
        cli = CalculatorCLI()
        
        # Test with a very large number
        from calculator.core.result import OperationResult
        result = OperationResult(value=1e10)
        formatted = cli.format_result(result)
        assert "Result:" in formatted
        
        # Test with a very small number
        result = OperationResult(value=1e-10)
        formatted = cli.format_result(result)
        assert "Result:" in formatted
        
        # Test with a whole number that's represented as float
        result = OperationResult(value=42.0)
        formatted = cli.format_result(result)
        # Should be formatted as integer
        assert "Result: 42" in formatted
    
    def test_calculator_with_value_error(self):
        """Test calculator handling of invalid number conversions."""
        calc = Calculator()
        
        # This should trigger a validation error when converting invalid string
        result = calc.calculate("not_a_number", "+", "5")
        assert result.is_error
        assert "Invalid operand1" in result.error_message
        
        result = calc.calculate("5", "+", "not_a_number")
        assert result.is_error
        assert "Invalid operand2" in result.error_message
    
    def test_cli_display_help(self):
        """Test the help display function."""
        cli = CalculatorCLI()
        
        captured_output = StringIO()
        
        with patch('sys.stdout', captured_output):
            cli.display_help()
        
        output = captured_output.getvalue()
        assert "Python Calculator Help" in output
        assert "Operations:" in output
        assert "+" in output  # Should mention basic operations