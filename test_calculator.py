import pytest

from calculator import calculate
from tokenizer import tokenize


@pytest.mark.parametrize("expression", [
    "3^*2",
    "abc",
    "",
    "  \t ",
    "~~3"
])
def test_invalid_expression(expression):
    with pytest.raises(ValueError):
        calculate(tokenize(expression))


@pytest.mark.parametrize("expression, expected", [
    ("2+3", 5),
    ("7-4", 3),
    ("3*4", 12),
    ("9/2", 4.5),
    ("2^3", 8),
    ("10%3", 1),
    ("7$2", 7),
    ("2&5", 2),
    ("3@6", 4.5),
    ("~3", -3),
    ("4!", 24),
    ("12.34#", 10),
    ("-2^2", -4),
    ("2+-2^2", 6),
    ("5--3", 8)
])

def test_simple_expression(expression, expected):
    tokens = tokenize(expression)
    result = calculate(tokens)
    assert result == pytest.approx(expected)

@pytest.mark.parametrize("expression, expected", [
    ("2 + --(3 + 4) * 2^2 - 6/3 + 10", 38),
    ("((2 + 3) * 4) - (6/2) + 5^2 + 8", 50),
    ("10 + 2 * (3 + 4) - (8%3)^2 + 5", 25),
    ("2 + (-2)^2 * (3 + 1) - (6/3)", 16),
    ("(2^3^2) / (6 + 2) + 3 * (5 - 1)", 20),
    ("(8/4*2) + (5 - 2)^2 - 10%3", 12),
    ("(7 $ 12) + (9 & 4) * 3 - (8/2)", 20),
    ("(7 @ 3!) * (8 - 6) + (12 / 4)", 16),
    ("(5! / 10) + (3 + 2)^2 - 7 * 2", 23),
    ("(123# + 99##) * (8 - 5) - 4!", 21),
    ("(12.34# + 5) * (6 / 2) - 3^2", 36),
    ("(0.1 + 0.2)# + (2 + 3) * 4 - 6", 17),
    ("(-2^2) + (2 + -2^2) * (4 - 1)", 14),
    ("(5 ---- 3) * (7 - 2) + (9 / 3)", 43),
    ("(2 * -(3 + 4)) + (8 - 2)^2 + 1", 23),
    ("(2 -- (3 + 4)) * (6 / 2) - 5!", -93),
    ("(~-3! + 4) * (9 - 7) + (2^3)", 28),
    ("~(3 + 4) * (2 - 5) + (12 % 5)", 23),
    ("(2^-3 + 0.5) * (10 - 2) + 4!", 29),
    ("((2 + 3) * (4 + 1))# + 3! * 2", 19),
])
def test_complex_expression(expression, expected):
    tokens = tokenize(expression)
    result = calculate(tokens)
    assert result == pytest.approx(expected)
