def factorial(number):
    """Calculate the factorial of a non-negative integer"""
    if number < 0 or number % 1 != 0:
        raise ValueError("Factorial requires a non-negative integer")

    result = 1

    for i in range(2, int(number) + 1):
        result *= i

    return result


def sum_digits(number):
    """Calculate the sum of the digits of a positive number"""
    if number <= 0:
        raise ValueError("Digit sum requires a positive number")
    result = 0

    number_str = str(number)
    number_str = number_str.split("e")[0]

    for char in number_str:
        if char.isdigit():
            result += int(char)

    return result


OPERATORS = {
    "+": (1, "binary", lambda a, b: a + b),
    "-": (1, "binary", lambda a, b: a - b),
    "*": (2, "binary", lambda a, b: a * b),
    "/": (2, "binary", lambda a, b: a / b),
    "^": (3, "binary", pow),
    "%": (4, "binary", lambda a, b: a % b),
    "$": (5, "binary", lambda a, b: a if a > b else b),
    "&": (5, "binary", lambda a, b: a if a < b else b),
    "@": (5, "binary", lambda a, b: (a + b) / 2),
    "~": (6, "prefix", lambda a: -a),
    "!": (6, "postfix", factorial),
    "#": (6, "postfix", sum_digits),
}


def calculate_operation(num1, operator, num2):
    """Apply a binary operator to two numbers"""
    if operator not in OPERATORS or OPERATORS[operator][1] != "binary":
        raise ValueError("Expected a binary operator")

    operation = OPERATORS[operator][2]
    result = operation(num1, num2)

    if isinstance(result, complex):
        raise ValueError("Result is not real")

    return result
