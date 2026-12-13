# ATM / Banking Simulation System (Python)

## 1. Project Description

A multi-account ATM and banking simulation built in Python. The `while` loop controls the main menu, login attempts, input validation, and statement printing. All data is saved in a JSON file, so balances and history are remembered the next time the program runs.

## 2. Project Objective

To combine `while` loops with classes, file handling, exception handling, hashing, and real-world banking rules in one complete project.

## 3. Technologies Used

- Language: Python 3
- Modules: `json`, `os`, `hashlib`, `datetime`
- Documentation: Markdown
- Version Control: GitHub

## 4. Requirements

- Python 3.6 or above
- No external libraries needed (only built-in modules)
- A terminal, VS Code, IDLE, or any Python environment that allows typing input

## 5. Key Features

**Accounts**
- Multiple accounts with unique account numbers
- Create a new account (name, mobile, PIN, opening deposit)
- Two demo accounts included for testing

**Security**
- PIN is stored as a salted SHA-256 hash, never as plain text
- Only 3 wrong PIN attempts, then the account is blocked (saved in file)
- Unblock using the registered mobile number and set a new PIN
- Weak PINs (1111, 1234, 4321) are rejected for new PINs
- PIN confirmation is required for money transfer
- Receiver name is masked during transfer

**Transactions**
- Check balance
- Deposit (maximum Rs. 100,000 per transaction)
- Withdraw (multiples of 100, Rs. 20,000 per transaction, Rs. 50,000 per day)
- Transfer money between accounts with confirmation
- Minimum balance of Rs. 500 must be maintained
- Receipt with a unique Transaction ID for every transaction

**Statements and Details**
- Mini statement (last 5 transactions)
- Full statement with option to save it as a `.txt` file
- Account details (masked mobile number, daily withdrawal limit left, status)
- Change PIN with old PIN check and confirmation

**Quality**
- Input validation using `while` loops everywhere
- Class-based design
- Friendly message when input is not available (EOFError)

## 6. How to Run

```
python atm_system.py
```

### Demo accounts

| Account Number | Name | PIN | Balance |
|---|---|---|---|
| 1000000001 | Vivek Kumar | 1234 | Rs. 10,000 |
| 1000000002 | Rahul Sharma | 4321 | Rs. 5,000 |

These accounts are for testing only.

The file `atm_data.json` is created automatically after the first transaction. To reset everything, delete that file.

## 7. Bank Rules (can be changed at the top of the code)

| Rule | Value |
|---|---|
| Maximum PIN attempts | 3 |
| Minimum balance | Rs. 500 |
| Minimum opening deposit | Rs. 500 |
| Maximum deposit per transaction | Rs. 100,000 |
| Withdrawal per transaction | Rs. 20,000 |
| Withdrawal per day | Rs. 50,000 |
| Transfer per transaction | Rs. 50,000 |

## 8. Project Structure

| Method | Description |
|---|---|
| load_data() / save_data() | Read and write all data in JSON |
| create_account() | Register a new account |
| login() / unblock() | PIN attempts loop, block and unblock |
| deposit() / withdraw() | Update balance with all rules and receipt |
| transfer() | Send money to another account |
| mini_statement() / full_statement() | Print history using a while loop |
| account_details() | Show account information |
| change_pin() | Change PIN safely |
| session() | Menu after login |
| run() | Main menu loop |

### Project Files

- `atm_system.py` – Complete program.
- `README.md` – Project documentation.
- `atm_data.json` – Created automatically when the program runs (stores all account data).
- `statement_<account>.txt` – Created only if you save a statement.

## 9. Output (sample run)

### Login and Withdraw

```
=== ATM / BANKING SIMULATION SYSTEM ===

1. Login
2. Create New Account
3. Exit
Enter your choice (1-3): 1

--- LOGIN ---
Enter account number: 1000000001
Enter your 4-digit PIN: 1234

Welcome, Vivek Kumar!

Enter your choice (1-9): 3
Enter amount to withdraw: 2500

===== WITHDRAWAL SUCCESSFUL =====
Transaction ID    : TXN000002
Amount withdrawn  : Rs. 2,500
Remaining balance : Rs. 12,500
=================================
```

### Rules in action

```
Enter amount to withdraw: 250
Amount must be a multiple of 100.
Available balance: Rs. 12,500

Enter amount to withdraw: 25000
Limit per transaction is Rs. 20,000.
Available balance: Rs. 12,500

Enter amount to withdraw: 4600
Insufficient balance. Minimum balance of Rs. 500 must be maintained.
Available balance: Rs. 5,000

Enter amount to withdraw: 20000
Daily limit exceeded. You can withdraw only Rs. 7,500 more today.
Available balance: Rs. 69,500
```

### Transfer Money

```
--- TRANSFER MONEY ---
Enter receiver account number: 1000000002
Receiver name: R***l S****a
Enter amount to transfer: 3000
Send Rs. 3,000 to R***l S****a? (y/n): y
Enter your PIN to confirm: 1234

===== TRANSFER SUCCESSFUL =====
Transaction ID    : TXN000003
To account        : 1000000002
Amount sent       : Rs. 3,000
Remaining balance : Rs. 9,500
===============================
```

### Mini Statement

```
--- Last 5 Transactions ---
2026-12-13 05:38:39 | OPENING   | Opening      |    Rs. 10,000 | Bal:    Rs. 10,000 | Account opened
2026-12-13 05:38:39 | TXN000001 | Deposit      |     Rs. 5,000 | Bal:    Rs. 15,000
2026-12-13 05:38:39 | TXN000002 | Withdraw     |     Rs. 2,500 | Bal:    Rs. 12,500
2026-12-13 05:38:39 | TXN000003 | Transfer Out |     Rs. 3,000 | Bal:     Rs. 9,500 | To 1000000002
```

### Account Details

```
--- ACCOUNT DETAILS ---
Name               : Vivek Kumar
Account number     : 1000000001
Mobile             : 98******10
Balance            : Rs. 9,500
Opened on          : 2026-12-13
Withdraw left today: Rs. 47,500
Status             : Active
```

### Create New Account

```
--- CREATE NEW ACCOUNT ---
Enter your full name: Amit Verma
Enter 10-digit mobile number: 9988776655
Set a 4-digit PIN: 1357
Confirm PIN: 1357
Opening deposit (minimum Rs. 500): 2000

===== ACCOUNT CREATED =====
Account holder : Amit Verma
Account number : 1000000003
Opening balance: Rs. 2,000
Remember your account number and PIN.
===========================
```

### Card Blocked and Unblock

```
Enter your 4-digit PIN: 1111
Wrong PIN. Attempts left: 2
Enter your 4-digit PIN: 2222
Wrong PIN. Attempts left: 1
Enter your 4-digit PIN: 3333
Card blocked! Too many wrong attempts.

--- LOGIN ---
Enter account number: 1000000003
This account is blocked because of wrong PIN attempts.
Do you want to unblock it using your mobile number? (y/n): y
Enter registered mobile number: 9988776655
Set a new 4-digit PIN: 2468
Account unblocked and PIN reset. Please login again.
```

## 10. Concepts Used

- while Loop (menus, login attempts, validation, statement printing)
- Classes, objects, `self`, `@staticmethod`
- Hashing with `hashlib` (SHA-256 with salt)
- JSON file read and write
- `try` / `except` (file errors, EOFError, KeyboardInterrupt)
- `datetime` for timestamps and daily limits
- Dictionaries and lists, list slicing (`[-5:]`)
- String formatting (f-strings, alignment, thousands separator)
- Constants and business rules

## 11. Advantages

- Supports multiple accounts with unique account numbers.
- PINs are stored as salted hashes, not as plain text.
- Follows real banking rules: minimum balance, daily limit, and per-transaction limit.
- Every transaction has a unique ID, and full statements can be saved to a file.
- Data is saved, so balances remain after the program is closed.
- Input validation prevents invalid values and crashes.
- Needs only Python, no extra installation.

## 12. Limitations

- It is a learning simulation, not a real banking system.
- Data is stored in a JSON file, not in a database.
- Not safe for many users at the same time, because there is no file locking.
- A 4-digit PIN has only 10,000 combinations, so a hashed PIN can be cracked quickly if someone gets the data file.
- The data file can be edited by anyone who has access to it.
- Console based only, with no graphical interface and no admin panel.

## 13. Future Improvements

- Add an admin login to view all accounts
- Interest calculation for savings accounts
- Loan EMI calculator
- Currency formatting in Indian style (Rs. 1,00,000)
- GUI version using Tkinter
- Store data in a MySQL database (connect with your SQL project)

## 14. Author

**Name:** Vivek Kumar | **Level:** Advanced | **Technology:** Python

## 15. Conclusion

This project helped me understand how the `while` loop can power a complete application. I combined menus, validation, classes, file handling, and hashing to build a banking simulation with real-world rules.

It strengthened my Python fundamentals and is a step towards connecting Python with a database like MySQL in the future.
