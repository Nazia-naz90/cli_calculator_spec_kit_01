"""
Command-line interface for the calculator.
Following Python Language Standards with proper type hints and docstrings.
"""

import sys
from typing import Optional
from ..core.operations import Calculator
from ..core.result import OperationResult


class CalculatorCLI:
    """
    Command-line interface for the calculator application.
    """
    
    def __init__(self):
        """Initialize the CLI calculator."""
        self.calculator = Calculator()
        
    def display_help(self):
        """Display help information for the calculator."""
        help_text = """
Python Calculator Help
=====================

Usage:
  python -m calculator                 # Start interactive mode
  python -m calculator <num1> <op> <num2>  # Calculate directly

Operations:
  +  : Addition
  -  : Subtraction
  *  : Multiplication
  /  : Division
  ^  : Power (e.g., 2 ^ 3 = 8)
  ** : Power (alternative to ^)
  %  : Percentage (e.g., 100 % 5 = 5% of 100 = 5)
  sqrt: Square root (e.g., sqrt 25 = 5)

Examples:
  python -m calculator 5 + 3
  python -m calculator 10 sqrt    # Square root of 10
  python -m calculator 2 ^ 8      # 2 to the power of 8

Commands:
  help  : Show this help message
  quit  : Exit the calculator
  exit  : Exit the calculator
        """
        print(help_text)
    
    def parse_input(self, user_input: str) -> tuple:
        """
        Parse user input into operands and operator.
        
        Args:
            user_input: Raw user input string
            
        Returns:
            A tuple of (operand1, operator, operand2) or (None, command, None) for special commands
        """
        parts = user_input.strip().split()
        
        # Handle special commands
        if len(parts) == 1:
            cmd = parts[0].lower()
            if cmd in ['quit', 'exit', 'q']:
                return (None, 'quit', None)
            elif cmd == 'help':
                return (None, 'help', None)
        
        # Handle calculation
        if len(parts) == 1:
            # This might be a square root operation
            if parts[0].lower() == 'sqrt':
                return (None, 'invalid', None)  # Need more input
            else:
                # Single value might be a square root command like "sqrt 25"
                return (None, 'invalid', None)
        elif len(parts) == 2:
            # This could be a square root: "sqrt 25"
            if parts[0].lower() == 'sqrt':
                return (parts[1], 'sqrt', None)
            else:
                return (None, 'invalid', None)
        elif len(parts) == 3:
            # Standard operation: "5 + 3" or "2 ^ 8"
            operand1, operator, operand2 = parts
            return (operand1, operator, operand2)
        else:
            return (None, 'invalid', None)
    
    def format_result(self, result: OperationResult) -> str:
        """
        Format the result for display.
        
        Args:
            result: OperationResult to format
            
        Returns:
            Formatted string representation of the result
        """
        if result.is_error:
            return f"Error: {result.error_message}"
        else:
            # Format the result to avoid unnecessary decimals
            if isinstance(result.value, float) and result.value.is_integer():
                return f"Result: {int(result.value)}"
            elif isinstance(result.value, float):
                # Format float to avoid floating point precision issues
                return f"Result: {result.value:.10g}"
            else:
                return f"Result: {result.value}"
    
    def run_interactive(self):
        """Run the calculator in interactive mode."""
        print("Python Calculator - Interactive Mode")
        print("Enter 'help' for instructions or 'quit' to exit")
        print("-" * 40)
        
        while True:
            try:
                user_input = input("calc> ").strip()
                
                if not user_input:
                    continue
                
                # Parse the input
                operand1, operator, operand2 = self.parse_input(user_input)
                
                if operator == 'quit':
                    print("Goodbye!")
                    break
                elif operator == 'help':
                    self.display_help()
                elif operator == 'sqrt':
                    # Handle square root operation
                    result = self.calculator.calculate(operand1, 'sqrt')
                    print(self.format_result(result))
                elif operator == 'invalid':
                    print("Invalid input. Type 'help' for instructions.")
                else:
                    # Handle standard operations
                    result = self.calculator.calculate(operand1, operator, operand2)
                    print(self.format_result(result))
                    
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break
    
    def run_with_args(self, args: list):
        """
        Run the calculator with command-line arguments.
        
        Args:
            args: List of command-line arguments [operand1, operator, operand2] or [operator, operand]
        """
        if len(args) == 0:
            self.run_interactive()
        elif len(args) == 1 and args[0].lower() == 'help':
            self.display_help()
        elif len(args) == 2 and args[0].lower() == 'sqrt':
            # Handle: python -m calculator sqrt 25
            result = self.calculator.calculate(args[1], 'sqrt')
            print(self.format_result(result))
        elif len(args) == 3:
            # Handle: python -m calculator 5 + 3
            operand1, operator, operand2 = args
            result = self.calculator.calculate(operand1, operator, operand2)
            print(self.format_result(result))
        else:
            print("Invalid arguments. Use 'python -m calculator help' for instructions.")
            sys.exit(1)


def main():
    """Main entry point for the calculator CLI."""
    cli = CalculatorCLI()
    cli.run_with_args(sys.argv[1:])


if __name__ == "__main__":
    main()