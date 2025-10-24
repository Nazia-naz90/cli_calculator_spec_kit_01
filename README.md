# Python Calculator

Python Calculator is a calculator application built with Python, following a specification-first approach with templates, commands, and structured workflows.

## Purpose

Python Calculator provides a simple yet robust calculator implementation by offering:
- Basic arithmetic operations (addition, subtraction, multiplication, division)
- Advanced mathematical operations
- Proper error handling (e.g., division by zero)
- Clean, well-documented code following Python standards (PEP 8, type hints, docstrings)
- Comprehensive test coverage with test-driven development approach

## Getting Started

1. Clone the repository and navigate to the project directory

2. Set up the Python environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Run the calculator:
   ```bash
   python -m calculator
   ```

4. Run the tests:
   ```bash
   pytest
   ```

## Directory Structure

- `calculator/` - Contains the main calculator source code
  - `core/` - Core calculator operations and logic
  - `ui/` - User interface components
  - `utils/` - Utility functions
- `tests/` - Unit and integration tests
- `.specify/` - Specification templates and project memory
  - `templates/` - Standardized templates for various specification types
  - `memory/` - Project constitution and other persistent information

## Development

The project follows these core principles outlined in the constitution:
- Python Language Standards: PEP 8, type hints, docstrings
- Test-Driven Development: Comprehensive unit tests before implementation
- Error Handling: Graceful handling of all error conditions
- Minimal Viable Product: Basic operations first, then advanced features
- Code Quality: Minimum 90% test coverage, linting compliance

## Testing

All calculator functionality is thoroughly tested:
- Unit tests for individual operations
- Error condition tests
- Edge case validation
- Integration tests for complete user journeys

Run tests with: `pytest --cov=calculator`

## Philosophy

Python Calculator follows a specification-first approach, ensuring that all development activities are grounded in clear, well-defined requirements before implementation begins. This leads to a robust, maintainable, and well-tested calculator application that handles all user inputs gracefully.