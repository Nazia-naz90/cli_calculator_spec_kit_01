# Python Calculator

A comprehensive calculator application built with Python, providing basic and advanced mathematical operations with proper error handling.

## Features

- Basic arithmetic operations: addition (+), subtraction (-), multiplication (*), division (/)
- Advanced operations: power (^ or **), square root (sqrt), percentage (%)
- Input validation and error handling
- Command-line interface
- Comprehensive test coverage

## Requirements

- Python 3.7+
- pytest (for running tests)

## Installation

1. Clone or download the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Interactive Mode
Run the calculator in interactive mode:
```bash
python -m calculator
```

### Direct Calculation
Perform a calculation directly:
```bash
python -m calculator 5 + 3
python -m calculator 2 ^ 8
python -m calculator sqrt 25
```

### Help
Show help information:
```bash
python -m calculator help
```

## Supported Operations

- **Basic**: `+`, `-`, `*`, `/`
- **Power**: `^` or `**` (e.g., `2 ^ 3` = 8)
- **Percentage**: `%` (e.g., `100 % 5` calculates 5% of 100)
- **Square Root**: `sqrt` (e.g., `sqrt 16` = 4)

## Error Handling

The calculator handles various error conditions gracefully:
- Division by zero
- Invalid inputs
- Invalid operators
- Mathematical errors (e.g., square root of negative numbers)

## Architecture

- `calculator/core/` - Core operations and data models
- `calculator/ui/` - User interface components
- `calculator/utils/` - Utility functions like validation
- `calculator/errors.py` - Custom exception classes
- `tests/` - Comprehensive test suite

## Running Tests

To run all tests:
```bash
python -m pytest tests/
```

To run tests with coverage:
```bash
python -m pytest tests/ --cov=calculator
```

## Development

This project follows:
- Python Language Standards (PEP 8, type hints, docstrings)
- Test-Driven Development practices
- Error handling principles
- Code quality standards with 90%+ test coverage