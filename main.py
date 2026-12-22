from tokenizer import tokenize
from calculator import calculate


def main():
    """Read and calculate expressions until the user enters exit"""
    while True:
        expression = input("Enter an expression or exit: ")

        if expression.lower() == "exit":
            break

        try:
            tokens = tokenize(expression)
            result = calculate(tokens)
            print(result)

        except (ValueError, ZeroDivisionError, OverflowError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
