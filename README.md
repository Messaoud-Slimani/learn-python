# learn-python
A repository with exercises from the Learn Python course.

## How to run
```bash
python3 06-final-project/main.py
```
## Features
Interactive menu loop that continues until 0 is entered.
Basic operations: addition (1), subtraction (2), multiplication (3), and division (4) using float numbers.
Zero-division protection displaying can't divide by zero!.
Handles invalid menu choices by printing Unknown option.

## Limitations
Crashes (ValueError) if non-numeric text is entered.
Flawed initialization (choice = int) instead of an integer value.
Prints Unknown option when 0 is entered before terminating the loop.
Tests

## Tests
Addition: 1, then 5 and 3          Result: 8.0
Subtraction: 2, then 10 and 4      Result: 6.0
Multiplication: 3, then 6 and 2.5  Result: 15.0
Exit: 0                            ends the program