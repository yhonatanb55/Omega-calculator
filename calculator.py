from operators import OPERATORS, calculate_operation


def calculate_flat(tokens: list) -> float:
    """Calculate an expression without parentheses"""
    tokens = handle_minus(tokens)
    tokens = handle_unary(tokens)

    if not tokens or len(tokens) % 2 == 0:
        raise ValueError("Expected a number or a complete expression")

    for i in range(0, len(tokens), 2):
        if not isinstance(tokens[i], (int, float)):
            raise ValueError("Expected a number")

    max_priority = max(value[0] for value in OPERATORS.values())

    for priority in range(max_priority, 0, -1):
        new_tokens = [tokens[0]]

        for i in range(1, len(tokens), 2):
            operator = tokens[i]
            right = tokens[i + 1]

            if operator not in OPERATORS or OPERATORS[operator][1] != "binary":
                raise ValueError("Expected a binary operator")

            if OPERATORS[operator][0] == priority:
                left = new_tokens.pop()
                result = calculate_operation(left, operator, right)
                new_tokens.append(result)

            else:
                new_tokens.extend([operator, right])

        tokens = new_tokens

    return tokens[0]


def calculate(tokens: list) -> float:
    """Solve the innermost parentheses first"""
    tokens = tokens.copy()

    while ")" in tokens:
        end = tokens.index(")")
        start = -1

        for i in range(end):
            if tokens[i] == "(":
                start = i

        if start == -1:
            raise ValueError("Missing opening parenthesis")

        if start + 1 == end:
            raise ValueError("Empty parentheses")

        result = calculate_flat(tokens[start + 1:end])
        tokens[start:end + 1] = [result]

    if "(" in tokens:
        raise ValueError("Missing closing parenthesis")

    return calculate_flat(tokens)


def handle_minus(tokens: list) -> list:
    """Handle subtraction, unary minus and negative signs"""
    result = []
    i = 0

    while i < len(tokens):
        if tokens[i] != "-":
            result.append(tokens[i])
            i += 1
            continue

        count = 0

        while i < len(tokens) and tokens[i] == "-":
            count += 1
            i += 1

        if not result:
            if i == len(tokens) or not isinstance(tokens[i], (int, float)):
                raise ValueError("Invalid unary minus")

            if count % 2 == 1:
                result.extend([0, "-"])

            continue

        previous = result[-1]

        if isinstance(previous, (int, float)) or (OPERATORS[previous][1] == "postfix"):
            result.append("-")
            count -= 1

        if count == 0:
            continue

        if i == len(tokens) or not isinstance(tokens[i], (int, float)):
            raise ValueError("Expected a number after minus")

        number = tokens[i]

        if count % 2 == 1:
            number = -number

        result.append(number)
        i += 1

    return result


def handle_unary(tokens: list) -> list:
    """Apply unary operators from left to right"""

    result = []
    i = 0

    while i < len(tokens):
        token = tokens[i]

        if token in OPERATORS and OPERATORS[token][1] == "prefix":
            if (
                    i + 1 >= len(tokens)
                    or not isinstance(tokens[i + 1], (int, float))
            ):
                raise ValueError(f"Expected a number after {token}")

            number = tokens[i + 1]
            operator_info = OPERATORS[token]
            operation = operator_info[2]
            answer = operation(number)
            result.append(answer)
            i += 2

        elif token in OPERATORS and OPERATORS[token][1] == "postfix":
            if not result or not isinstance(result[-1], (int, float)):
                raise ValueError("Expected a number before operator")

            number = result.pop()
            operation = OPERATORS[token][2]
            result.append(operation(number))
            i += 1

        else:
            result.append(token)
            i += 1

    return result
