# Python Calculator - Data Model

## Core Entities

### CalculatorOperation
- **operation_type**: string (add, subtract, multiply, divide, etc.)
- **operand1**: number (first number in the operation)
- **operand2**: number (second number in the operation)
- **result**: number (result of the calculation, optional until calculated)
- **error**: string (error message if operation fails, optional)

### OperationResult
- **value**: number (the numeric result of an operation)
- **is_error**: boolean (indicates if the operation resulted in an error)
- **error_message**: string (description of error if applicable, optional)

### ValidationError
- **message**: string (descriptive error message)
- **code**: string (error code for classification)

## Relationships

- CalculatorOperation may have one OperationResult after execution
- OperationResult may have one ValidationError if an error occurred

## Constraints

- operand1 and operand2 must be valid numeric values
- division operation must check for division by zero before execution
- All fields follow Python typing annotations for type safety