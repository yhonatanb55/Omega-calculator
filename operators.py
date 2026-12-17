OPERATORS = {
    "+": 1,
    "-": 1,
    "*": 2,
    "/": 2,
}

def calculate_operation(num1, operator, num2):
    if operator == "+":
        return num1 + num2

    elif operator == "-":
        return num1 - num2

    elif operator == "*":
        return num1 * num2

    elif operator == "/":
        if num2==0:
            raise ZeroDivisionError("Cannot divide by zero")
        return num1 / num2

    else:
        raise ValueError("Invalid operator")