# Simple Calculator

A lightweight Python command-line calculator that performs basic arithmetic and exponentiation with input validation, error handling, and clean result formatting.

Built using **Python 3** with zero external dependencies (standard library only).

## Description

This interactive CLI tool prompts the user for two numeric values and an arithmetic operator, validates each input before computing, and displays the formatted result. After each calculation, the user can choose to perform another calculation or exit cleanly.

## Features

- **Supported Operations:**
  - Addition (`+`)
  - Subtraction (`-`)
  - Multiplication (`*`, also accepts `x` and `X`)
  - Division (`/`)
  - Exponentiation (`**`, also accepts `^`)
- **Operator Normalization:** Automatically displays aliases `x`/`X` as `*` and `^` as `**` in the result output.
- **Input Validation:** Continuously re-prompts until valid numeric values (`float`) are entered, and rejects unsupported operators before asking for the second number.
- **Error Handling:** Gracefully catches division by zero (`Math Error: Cannot divide by zero.`) and invalid operators (`Input Error: ...`) without crashing.
- **Clean Result Formatting:**
  - Prints exact whole-number results as integers (e.g., `4.0` displays as `4`).
  - Rounds non-integer floating-point results to **6 decimal places**.
- **Repeat Calculation Loop:** Lets users run multiple calculations in a single session and exits on any response other than `y` (case-insensitive).

## Run Instructions

### Prerequisites

- **Python 3.x** (no external packages required)

### Steps

1. Save the source code as a Python file (for example, `calculator.py`).
2. Open a terminal in the folder containing that file.
3. Run:

```bash
python calculator.py
```

*(On some systems, use `python3 calculator.py`.)*

## Example Usage

```text
=== Simple Calculator ===
Enter first number: 10
Enter operator (+, -, *, /, **): /
Enter second number: 4
Result: 10.0 / 4.0 = 2.5

Do another calculation? (y/n): y
Enter first number: 2
Enter operator (+, -, *, /, **): ^
Enter second number: 3
Result: 2.0 ** 3.0 = 8

Do another calculation? (y/n): n
Exiting Simple Calculator. Goodbye!
```

## Function Reference

| Function | Purpose |
|----------|---------|
| `calculate(num1, operator, num2)` | Performs the arithmetic operation and returns the result; raises `ZeroDivisionError` for division by zero and `ValueError` for unsupported operators. |
| `get_number(prompt)` | Reads user input in a loop until a valid `float` value is provided. |
| `main()` | Runs the interactive CLI loop, handles validation and formatting, prints results/errors, and manages continuation. |

## Edge Cases Handled

- Non-numeric inputs (e.g., letters or blank input) re-prompt cleanly.
- Leading/trailing whitespace in numbers, operators, and the `y/n` prompt is stripped automatically.
- Unsupported operators display an error and restart the prompt loop without crashing.
- Division by zero prints `Math Error: Cannot divide by zero.` and allows continuing.
- Floating-point outputs like `8.0` are formatted cleanly as `8`, and repeating decimals are rounded to 6 decimal places.



