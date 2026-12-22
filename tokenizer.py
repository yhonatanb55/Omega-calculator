from operators import OPERATORS


def tokenize(expression: str) -> list:
    """Convert the expression into a list of tokens"""
    tokens = []
    current_number = ""

    for char in expression:

        if char.isdigit():
            current_number += char

        elif char == ".":
            if "." in current_number:
                raise ValueError("Invalid decimal number")
            current_number += char

        elif char in OPERATORS or char in "()":
            if current_number:
                tokens.append(float(current_number))
                current_number = ""

            tokens.append(char)

        elif char in (" ", "\t"):
            if current_number:
                tokens.append(float(current_number))
                current_number = ""

        else:
            raise ValueError(f"Invalid character: {char}")

    if current_number:
        tokens.append(float(current_number))

    return tokens
