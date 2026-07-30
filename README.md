# Basic Python Even or Odd Checker

My first terminal-based even or odd checker, built while learning Python fundamentals. Checks whether a number is even or odd using simple conditional logic and runs in a menu-driven loop.

## What it does

* Checks whether a number is even or odd
* Prevents negative numbers by displaying an error message
* Validates menu input so only valid choices are accepted
* Runs in a loop with a simple menu, allowing you to perform multiple checks until you choose to exit

## How to run it

```bash
python even_odd_checker.py
```

You'll see a menu:

```
1. Even or Odd Checker
2. Exit
```

* **1** — enter a number to check whether it's even or odd
* **2** — exit the program

## What I learned building this

* Using the modulo operator (`%`) to determine whether a number is even or odd
* Writing `if`/`elif`/`else` statements to handle different conditions
* Validating user input with a loop before continuing the program
* Using a `while True` loop with `break` to keep the program running until the user chooses to quit
* Handling invalid input, such as negative numbers, by displaying appropriate error messages
