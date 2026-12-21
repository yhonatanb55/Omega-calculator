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
    "!": (6, "postfix"),
    "#": (6, "postfix"),
}

git add operators.py

def calculate_operation(num1, operator, num2):
    if operator not in OPERATORS or OPERATORS[operator][1] != "binary":
        raise ValueError("Expected a binary operator")

    operation = OPERATORS[operator][2]
    result = operation(num1, num2)

    if isinstance(result, complex):
        raise ValueError("Result is not real")

    return result