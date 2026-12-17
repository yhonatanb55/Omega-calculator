OPERATORS = {
    "+": (1, "binary"),
    "-": (1, "binary"),
    "*": (2, "binary"),
    "/": (2, "binary"),
    "^": (3, "binary"),
    "%": (4, "binary"),
    "$": (5, "binary"),
    "&": (5, "binary"),
    "@": (5, "binary"),
    "~": (6, "prefix"),
    "!": (6, "postfix"),
    "#": (6, "postfix"),
}


def calculate_operation(num1, operator, num2):
    if operator == "+":
        return num1 + num2

    elif operator == "-":
        return num1 - num2

    elif operator == "*":
        return num1 * num2

    elif operator == "/":
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return num1 / num2

    else:
        raise ValueError("Invalid operator")