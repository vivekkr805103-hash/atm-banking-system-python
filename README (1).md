# Python While Loop Projects (Basic to Advanced)

A 3-level learning path for the `while` loop in Python, from simple counting programs to a complete ATM banking system.

## 1. Project Objective

To understand the `while` loop step by step: first the basic syntax, then logic building with functions, and finally a real-world project that combines loops with classes, file handling, and hashing.

## 2. Technologies Used

- Language: Python 3
- Modules: `random`, `json`, `os`, `hashlib`, `datetime` (all built-in)
- Documentation: Markdown
- Version Control: GitHub

## 3. Requirements

- Python 3.6 or above
- No external libraries needed
- A terminal, VS Code, or IDLE that allows typing input

## 4. Learning Path

| Level | Folder | What you build |
|---|---|---|
| 1 - Basic | `1_basic` | 8 simple programs: print, table, sum, factorial, countdown, even numbers, digit count, sum with user input |
| 2 - Intermediate | `2_intermediate` | Menu-driven logic: Fibonacci, Prime, Palindrome, Digit Sum, Armstrong, GCD, Guessing Game |
| 3 - Advanced | `3_advanced` | ATM / Banking System: multiple accounts, transfer, daily limits, hashed PIN, statements |

## 5. Project Structure

```
python-while-loop-projects/
├── README.md
├── 1_basic/
│   ├── basic_while_loop.py
│   └── README.md
├── 2_intermediate/
│   ├── intermediate_while_loop.py
│   └── README.md
└── 3_advanced/
    ├── atm_system.py
    └── README.md
```

## 6. How to Run

Open a terminal in the project folder and run any level:

```
python 1_basic/basic_while_loop.py
python 2_intermediate/intermediate_while_loop.py
python 3_advanced/atm_system.py
```

Each folder has its own README with sample output.

## 7. Concepts Covered

| Level | Concepts |
|---|---|
| Basic | while loop, counter, accumulator, increment/decrement, `input()`, sentinel value |
| Intermediate | functions, `while True` with `break`, input validation, lists, `random`, menu-driven programs |
| Advanced | classes and objects, JSON file handling, hashing, exception handling, `datetime`, banking rules |

## 8. Advantages

- Clear learning path from Basic to Advanced in one repository.
- Every level builds on the previous one.
- Code is tested and every folder includes sample output.
- Needs only Python, no extra libraries.

## 9. Limitations

- Console based, there is no graphical interface.
- Basic level programs stop with an error if text is entered instead of a number.
- The ATM stores data in a JSON file and is a learning simulation, not a real banking system.
- Programs focus on the `while` loop and do not compare it with the `for` loop.

## 10. How to Use This Repository

1. Start with `1_basic` and run the program.
2. Read the code and the README of each level.
3. Move to the next level only when you understand the current one.
4. Try changing the values and rules in the code to see what happens.

## 11. Future Improvements

- Add a `for` loop series with the same Basic to Advanced structure.
- Add input validation to the Basic level.
- Connect the ATM project to a MySQL database.
- Build a GUI version of the ATM using Tkinter.

## 12. Author

**Name:** Vivek Kumar

**Technology:** Python

## 13. Conclusion

This repository helped me understand how the `while` loop works, from simple counting to a complete banking application. Building each level on top of the last one made the concepts easier to learn and remember.
