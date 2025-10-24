"""
Additional tests for CLI interface to improve coverage.
"""

import sys
from io import StringIO
from unittest.mock import patch
from calculator.ui.cli import CalculatorCLI


class TestCalculatorCLIAdditional:
    """Additional test cases for CalculatorCLI class to improve coverage."""
    
    def setup_method(self):
        """Set up the CLI for each test."""
        self.cli = CalculatorCLI()
    
    def test_run_with_args_help(self):
        """Test running with help argument."""
        # Capture the output
        captured_output = StringIO()
        
        # Patch print function to capture output
        with patch('sys.stdout', captured_output):
            try:
                self.cli.run_with_args(['help'])
            except SystemExit:
                pass  # Expected when help is displayed
        
        output = captured_output.getvalue()
        assert "Python Calculator Help" in output
    
    def test_run_with_args_invalid_args(self):
        """Test running with invalid arguments."""
        import pytest
        from io import StringIO
        from unittest.mock import patch
        
        # Capture the output
        captured_output = StringIO()
        
        # Patch print function to capture output
        with patch('sys.stdout', captured_output):
            # Using a context manager to catch SystemExit
            try:
                self.cli.run_with_args(['invalid', 'args', 'here', 'extra'])
            except SystemExit:
                pass  # Expected when invalid args are provided
        
        output = captured_output.getvalue()
        assert "Invalid arguments" in output
    
    def test_run_with_args_sqrt_operation(self):
        """Test running with square root operation."""
        # Test the sqrt operation via command line args
        import sys
        from io import StringIO
        from unittest.mock import patch
        
        captured_output = StringIO()
        original_argv = sys.argv[:]
        
        try:
            with patch('sys.stdout', captured_output):
                # Simulate command line: python -m calculator sqrt 16
                self.cli.run_with_args(['sqrt', '16'])
        except SystemExit:
            pass
        
        output = captured_output.getvalue()
        # Should contain result for sqrt(16) = 4
        assert "Result: 4" in output
    
    def test_run_with_args_basic_operation(self):
        """Test running with basic operation."""
        import sys
        from io import StringIO
        from unittest.mock import patch
        
        captured_output = StringIO()
        original_argv = sys.argv[:]
        
        try:
            with patch('sys.stdout', captured_output):
                # Simulate command line: python -m calculator 5 + 3
                self.cli.run_with_args(['5', '+', '3'])
        except SystemExit:
            pass
        
        output = captured_output.getvalue()
        # Should contain result for 5 + 3 = 8
        assert "Result: 8" in output
    
    def test_parse_input_edge_cases(self):
        """Test parsing input edge cases."""
        # Test empty input
        operand1, operator, operand2 = self.cli.parse_input("")
        # When input is empty, split() returns an empty list, so parts is []
        # Since len(parts) == 0, it doesn't match any condition and returns (None, 'invalid', None)
        assert operand1 is None
        assert operator == 'invalid'
        assert operand2 is None
        
        # Test invalid single word that's not a command
        operand1, operator, operand2 = self.cli.parse_input("invalid")
        assert operand1 is None
        assert operator == 'invalid'  # This would be considered an invalid operation
        assert operand2 is None
        
        # Test too many parts
        operand1, operator, operand2 = self.cli.parse_input("one two three four five")
        assert operand1 is None
        assert operator == 'invalid'
        assert operand2 is None
    
    def test_format_result_various_types(self):
        """Test formatting results of various numeric types."""
        from calculator.core.result import OperationResult
        
        # Test large integer result
        result = OperationResult(value=1000000)
        formatted = self.cli.format_result(result)
        assert formatted == "Result: 1000000"
        
        # Test very small decimal
        result = OperationResult(value=0.00001)
        formatted = self.cli.format_result(result)
        assert "Result: 1e-05" in formatted or "Result: 1e-05" in formatted or "Result: 0.00001" in formatted
        
        # Test negative result
        result = OperationResult(value=-5.5)
        formatted = self.cli.format_result(result)
        assert "Result: -5.5" in formatted