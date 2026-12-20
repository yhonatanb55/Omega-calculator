from operators import OPERATORS, calculate_operation


def calculate_flat(tokens: list) -> float:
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