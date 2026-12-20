def calculate(num1, operator, num2):
    """Perform arithmetic and return the result."""
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator in ("*", "x", "X"):
        return num1 * num2
    elif operator == "/":
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return num1 / num2
    elif operator in ("**", "^"):
        return num1 ** num2
    else:
        raise ValueError(f"Unsupported operator '{operator}'. Use +, -, *, /, or **.")


def get_number(prompt):
    """Read and validate a float number from user input."""
    while True:
        raw_value = input(prompt).strip()
        try:
            return float(raw_value)
        except ValueError:
            print("Invalid input: Please enter a numeric value (e.g., 10 or 3.5).")


def main():
    print("=== Simple Calculator ===")
    while True:
        num1 = get_number("Enter first number: ")
        operator = input("Enter operator (+, -, *, /, **): ").strip()

        if operator not in ("+", "-", "*", "x", "X", "/", "**", "^"):
            print("Invalid operator. Please choose from +, -, *, /, or **.")
            continue

        num2 = get_number("Enter second number: ")

        try:
            result = calculate(num1, operator, num2)
            # Display clean integer format when result is an exact whole number
            if isinstance(result, float) and result.is_integer():
                display_result = int(result)
            else:
                display_result = round(result, 6) if isinstance(result, float) else result

            op_symbol = "**" if operator == "^" else ("*" if operator in ("x", "X") else operator)
            print(f"Result: {num1} {op_symbol} {num2} = {display_result}")
        except ZeroDivisionError as exc:
            print(f"Math Error: {exc}")
        except ValueError as exc:
            print(f"Input Error: {exc}")

        again = input("\nDo another calculation? (y/n): ").strip().lower()
        if again != "y":
            print("Exiting Simple Calculator. Goodbye!")
            break


if __name__ == "__main__":
    main()
