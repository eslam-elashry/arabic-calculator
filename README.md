# Arabic Calculator

A command-line calculator with an Arabic interface, written in Python. It takes
an operator and a list of numbers, and keeps running until you type `exit`.

The interesting part is not the arithmetic. It is getting Arabic to display
correctly in a Windows console, and keeping the calculation separate from the
conversation with the user.

## The Arabic problem

On Windows, Python defaults to the console's legacy code page, so Arabic input
and output come out as question marks or raise `UnicodeEncodeError`. Setting the
environment variable fixes it:

    setx PYTHONUTF8 1

`setx` writes the variable for the user, so it only takes effect in a new
terminal. To fix the current session without restarting:

    set PYTHONUTF8=1

Or for a single run:

    python -X utf8 calculator.py

## Design

Each operation is a separate function that takes any number of arguments:

- `sum_num(*nums)`
- `sub_num(first, *nums)` - the first number minus the rest
- `multiply(*nums)`
- `div_nums(first, *nums)`

`div_nums` returns `None` when it meets a zero instead of returning an error
string. That keeps the function responsible for arithmetic only; the loop
decides what to print. The empty-input check lives in the loop for the same
reason.

## Running it

    python calculator.py

    اختار العملية (+ - * /) أو اكتب exit للخروج: +
    ادخل الأرقام (مفصولة بمسافة): 3 4 5
    الناتج: 12.0

Results print with `round(result, 10)` so floating-point noise does not show:
`0.1 + 0.2` prints `0.3`, not `0.30000000000000004`.

## What it handles

- Any number of operands per operation
- Division by zero, reported without crashing
- Empty input
- Non-numeric input
- `exit` at either prompt
