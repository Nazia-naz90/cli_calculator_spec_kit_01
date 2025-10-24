"""
Tests for the main entry point of the calculator.
"""

import sys
from unittest.mock import patch
from calculator.main import main
from calculator.ui.cli import CalculatorCLI


class TestMain:
    """Test cases for the main entry point."""
    
    def test_main_runs_cli(self):
        """Test that main function runs the CLI."""
        # Patch sys.argv to simulate command line arguments
        with patch('sys.argv', ['calculator', 'help']):
            # Also patch the CLI's run_with_args method to avoid actually running
            with patch.object(CalculatorCLI, 'run_with_args') as mock_run:
                main()
                # Verify that run_with_args was called
                mock_run.assert_called_once_with(['help'])
    
    def test_main_with_different_args(self):
        """Test main with different command line arguments."""
        test_args = ['calculator', '2', '+', '3']
        
        with patch('sys.argv', test_args):
            with patch.object(CalculatorCLI, 'run_with_args') as mock_run:
                main()
                mock_run.assert_called_once_with(['2', '+', '3'])