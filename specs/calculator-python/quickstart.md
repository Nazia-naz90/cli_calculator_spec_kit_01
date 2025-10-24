# Python Calculator - Quickstart Guide

## Setup

1. Clone or create the project directory
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install pytest
   ```

## Running the Calculator

Once implemented, you can run the calculator:

```bash
python -m calculator
```

Or use it as a module:

```python
from calculator.core.operations import add, subtract, multiply, divide

result = add(5, 3)
print(result)  # Output: 8
```

## Running Tests

To run the test suite:

```bash
pytest
```

To run tests with coverage:

```bash
pytest --cov=calculator
```

## Development

1. Follow Test-Driven Development: write tests before implementing features
2. Ensure proper type hints and docstrings for all functions
3. Handle all error conditions gracefully
4. Maintain 90%+ test coverage