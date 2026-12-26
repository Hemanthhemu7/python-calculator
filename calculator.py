"""Hemanth M. - Python Calculator

Interactive command-line calculator supporting addition, subtraction,
multiplication, division, percentage, and exponentiation with input
validation and division-by-zero protection.
"""

import math


def get_number(prompt):
    """Prompt the user until a valid finite number is entered."""
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
            if not math.isfinite(value):
                print("Please enter a finite number.")
                continue
            return value
        except ValueError:
            print("Please enter valid numbers, such as 10 or 2.5.")


def format_result(value):
    """Format whole numbers without a trailing '.0'."""
    if value.is_integer():
        return str(int(value))
    return f"{value:g}"


def calculate(choice, num1, num2):
    """Perform the selected arithmetic operation and return (result, symbol)."""
    if choice == "1":
        return num1 + num2, "+"
    if choice == "2":
        return num1 - num2, "-"
    if choice == "3":
        return num1 * num2, "*"
    if choice == "4":
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return num1 / num2, "/"
    if choice == "5":
        if num2 == 0:
            raise ZeroDivisionError("Cannot calculate modulo by zero.")
        return num1 % num2, "%"
    if choice == "6":
        return num1 ** num2, "^"
    raise ValueError("Invalid operation.")


def main():
    print("===== HEMANTH'S PYTHON CALCULATOR =====")

    while True:
        print("\nChoose an operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Modulo (%)")
        print("6. Power (^)")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "7":
            print("Thank you for using my calculator. Goodbye!")
            break

        if choice not in ("1", "2", "3", "4", "5", "6"):
            print("Invalid choice. Please enter a number from 1 to 7.")
            continue

        num1 = get_number("Enter the first number: ")
        num2 = get_number("Enter the second number: ")

        try:
            result, symbol = calculate(choice, num1, num2)
        except ZeroDivisionError as error:
            print(f"{error} Please try again.")
            continue
        except OverflowError:
            print("Result is too large to display. Please try smaller numbers.")
            continue

        if not math.isfinite(result):
            print("Result is undefined or too large. Please try again.")
            continue

        print(f"Result: {format_result(num1)} {symbol} {format_result(num2)} = {format_result(result)}")


if __name__ == "__main__":
    main()
