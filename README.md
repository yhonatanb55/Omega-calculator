# Omega Calculator

A command-line calculator written in Python that supports
mathematical expressions with different operator priorities,
nested parentheses and unary operators.

## Features

- Basic arithmetic operations
- Operator precedence
- Nested parentheses
- Three different types of minus
- Factorial and digit sum
- Invalid input handling

## Project Structure

- main.py - Handles user input and output
- tokenizer.py - Converts expressions into tokens
- calculator.py - Evaluates expressions
- operators.py - Defines operators and their functions
- test_calculator.py - Contains automated tests

## How to Run

Run the calculator using:

```bash
python main.py
```

Enter a mathematical expression or type exit to quit.

## Examples

| Expression | Result |
|------------|--------|
| 2+3*4 | 14 |
| (2+3)*4 | 20 |
| -2^2 | -4 |
| 2+-2^2 | 6 |
| 5! | 120 |
| 123# | 6 |
| ~-3! | 6 |

## Testing

Install pytest:

```bash
pip install pytest
```

Run the tests:

```bash
python -m pytest -v
```

The project includes 40 tests covering invalid inputs,
simple expressions and complex expressions.