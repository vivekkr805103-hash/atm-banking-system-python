# ==========================================
# PROJECT: ATM / BANKING SIMULATION SYSTEM
# LEVEL: ADVANCED (WHILE LOOP)
# LANGUAGE: PYTHON 3
# ==========================================

import hashlib
import json
import os
from datetime import datetime

try:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
except NameError:  # __file__ is not defined in Jupyter / some online compilers
    BASE_DIR = os.getcwd()

DATA_FILE = os.path.join(BASE_DIR, "atm_data.json")

# ---------- Bank rules ----------
MAX_PIN_ATTEMPTS = 3
MIN_BALANCE = 500
MIN_OPENING_DEPOSIT = 500
MAX_DEPOSIT = 100000
PER_TXN_WITHDRAW_LIMIT = 20000
DAILY_WITHDRAW_LIMIT = 50000
TRANSFER_LIMIT = 50000


# ==========================================
# Helper functions
# ==========================================
def hash_pin(pin, salt):
    """Return a SHA-256 hash of the PIN (PIN is never stored as plain text)."""
    return hashlib.sha256((salt + pin).encode()).hexdigest()


def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def today():
    return datetime.now().strftime("%Y-%m-%d")


def money(amount):
    return f"Rs. {amount:,}"


def mask_mobile(mobile):
    return mobile[:2] + "******" + mobile[-2:]


def mask_name(name):
    words = name.split()
    masked = []
    i = 0
    while i < len(words):
        w = words[i]
        masked.append(w if len(w) <= 2 else w[0] + "*" * (len(w) - 2) + w[-1])
        i += 1
    return " ".join(masked)


def ask_amount(message):
    """Keep asking until the user enters a valid positive amount."""
    while True:
        value = input(message).strip()
        if value.isdigit() and int(value) > 0:
            return int(value)
        print("Please enter a valid amount greater than 0.")


def ask_new_pin(message="Enter new 4-digit PIN: "):
    """Keep asking until a valid and not-too-weak PIN is entered."""
    while True:
        pin = input(message).strip()
        if not (len(pin) == 4 and pin.isdigit()):
            print("PIN must be exactly 4 digits.")
        elif len(set(pin)) == 1 or pin in ("1234", "4321"):
            print("PIN is too easy (like 1111 or 1234). Choose a stronger PIN.")
        else:
            return pin


def ask_mobile():
    while True:
        mobile = input("Enter 10-digit mobile number: ").strip()
        if len(mobile) == 10 and mobile.isdigit() and mobile[0] in "6789":
            return mobile
        print("Enter a valid 10-digit mobile number (starts with 6-9).")


def ask_name():
    while True:
        name = input("Enter your full name: ").strip()
        if len(name) >= 3 and all(c.isalpha() or c == " " for c in name):
            return " ".join(name.split()).title()
        print("Name must have at least 3 letters (only letters and spaces).")


def ask_yes_no(message):
    while True:
        answer = input(message).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please type y or n.")


# ==========================================
# Bank class
# ==========================================
class Bank:
    def __init__(self):
        self.data = self.load_data()

    # ---------- Data handling ----------
    @staticmethod
    def new_account(acc_no, name, mobile, pin, balance):
        salt = os.urandom(8).hex()
        return {
            "acc_no": acc_no,
            "name": name,
            "mobile": mobile,
            "salt": salt,
            "pin_hash": hash_pin(pin, salt),
            "balance": balance,
            "blocked": False,
            "created": today(),
            "withdrawn_today": {"date": "", "amount": 0},
            "history": [
                {"id": "OPENING", "time": now(), "type": "Opening", "amount": balance,
                 "balance": balance, "note": "Account opened"}
            ],
        }

    @staticmethod
    def default_data():
        """Two demo accounts so the program can be tested immediately."""
        data = {"next_acc": 1000000003, "txn_counter": 0, "accounts": {}}
        demo = [
            ("1000000001", "Vivek Kumar", "9876543210", "1234", 10000),
            ("1000000002", "Rahul Sharma", "9123456780", "4321", 5000),
        ]
        i = 0
        while i < len(demo):
            acc_no, name, mobile, pin, balance = demo[i]
            data["accounts"][acc_no] = Bank.new_account(acc_no, name, mobile, pin, balance)
            i += 1
        return data

    def load_data(self):
        try:
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
            if all(k in data for k in ("accounts", "next_acc", "txn_counter")):
                return data
        except (FileNotFoundError, json.JSONDecodeError, OSError):
            pass
        return self.default_data()

    def save_data(self):
        try:
            with open(DATA_FILE, "w") as f:
                json.dump(self.data, f, indent=4)
        except OSError:
            print("Warning: could not save data.")

    def new_txn_id(self):
        self.data["txn_counter"] += 1
        return f"TXN{self.data['txn_counter']:06d}"

    def add_history(self, acc, kind, amount, txn_id, note=""):
        acc["history"].append({
            "id": txn_id, "time": now(), "type": kind, "amount": amount,
            "balance": acc["balance"], "note": note,
        })

    @staticmethod
    def withdrawn_today(acc):
        record = acc["withdrawn_today"]
        return record["amount"] if record["date"] == today() else 0

    @staticmethod
    def add_withdrawn_today(acc, amount):
        total = Bank.withdrawn_today(acc) + amount
        acc["withdrawn_today"] = {"date": today(), "amount": total}

    @staticmethod
    def check_pin(acc, pin):
        return hash_pin(pin, acc["salt"]) == acc["pin_hash"]

    @staticmethod
    def print_receipt(title, lines):
        print(f"\n===== {title} =====")
        i = 0
        while i < len(lines):
            print(lines[i])
            i += 1
        print("=" * (len(title) + 12))

    # ---------- Create account ----------
    def create_account(self):
        print("\n--- CREATE NEW ACCOUNT ---")
        name = ask_name()
        mobile = ask_mobile()
        pin = ask_new_pin("Set a 4-digit PIN: ")

        while True:
            confirm = input("Confirm PIN: ").strip()
            if confirm == pin:
                break
            print("PINs do not match. Try again.")

        while True:
            deposit = ask_amount(f"Opening deposit (minimum {money(MIN_OPENING_DEPOSIT)}): ")
            if deposit >= MIN_OPENING_DEPOSIT:
                break
            print(f"Minimum opening deposit is {money(MIN_OPENING_DEPOSIT)}.")

        acc_no = str(self.data["next_acc"])
        self.data["next_acc"] += 1
        self.data["accounts"][acc_no] = self.new_account(acc_no, name, mobile, pin, deposit)
        self.save_data()

        self.print_receipt("ACCOUNT CREATED", [
            f"Account holder : {name}",
            f"Account number : {acc_no}",
            f"Opening balance: {money(deposit)}",
            "Remember your account number and PIN.",
        ])

    # ---------- Login ----------
    def unblock(self, acc):
        print("This account is blocked because of wrong PIN attempts.")
        if not ask_yes_no("Do you want to unblock it using your mobile number? (y/n): "):
            return
        mobile = input("Enter registered mobile number: ").strip()
        if mobile != acc["mobile"]:
            print("Mobile number does not match. Account remains blocked.")
            return
        acc["pin_hash"] = hash_pin(ask_new_pin("Set a new 4-digit PIN: "), acc["salt"])
        acc["blocked"] = False
        self.save_data()
        print("Account unblocked and PIN reset. Please login again.")

    def login(self):
        print("\n--- LOGIN ---")
        acc_no = input("Enter account number: ").strip()
        acc = self.data["accounts"].get(acc_no)
        if acc is None:
            print("Account not found.")
            return None
        if acc["blocked"]:
            self.unblock(acc)
            return None

        attempts = 0
        while attempts < MAX_PIN_ATTEMPTS:
            pin = input("Enter your 4-digit PIN: ").strip()
            if self.check_pin(acc, pin):
                print(f"\nWelcome, {acc['name']}!")
                return acc
            attempts += 1
            left = MAX_PIN_ATTEMPTS - attempts
            if left > 0:
                print(f"Wrong PIN. Attempts left: {left}")

        acc["blocked"] = True
        self.save_data()
        print("Card blocked! Too many wrong attempts.")
        return None

    # ---------- Account features ----------
    def check_balance(self, acc):
        print(f"Current balance: {money(acc['balance'])}")

    def deposit(self, acc):
        amount = ask_amount("Enter amount to deposit: ")
        if amount > MAX_DEPOSIT:
            print(f"Maximum deposit per transaction is {money(MAX_DEPOSIT)}.")
            return
        acc["balance"] += amount
        txn = self.new_txn_id()
        self.add_history(acc, "Deposit", amount, txn)
        self.save_data()
        self.print_receipt("DEPOSIT SUCCESSFUL", [
            f"Transaction ID    : {txn}",
            f"Amount deposited  : {money(amount)}",
            f"Current balance   : {money(acc['balance'])}",
        ])

    def withdraw(self, acc):
        amount = ask_amount("Enter amount to withdraw: ")
        today_total = self.withdrawn_today(acc)
        error = None

        if amount % 100 != 0:
            error = "Amount must be a multiple of 100."
        elif amount > PER_TXN_WITHDRAW_LIMIT:
            error = f"Limit per transaction is {money(PER_TXN_WITHDRAW_LIMIT)}."
        elif today_total + amount > DAILY_WITHDRAW_LIMIT:
            left = DAILY_WITHDRAW_LIMIT - today_total
            error = f"Daily limit exceeded. You can withdraw only {money(left)} more today."
        elif acc["balance"] - amount < MIN_BALANCE:
            error = f"Insufficient balance. Minimum balance of {money(MIN_BALANCE)} must be maintained."

        if error:
            print(error)
            print(f"Available balance: {money(acc['balance'])}")
            return

        acc["balance"] -= amount
        self.add_withdrawn_today(acc, amount)
        txn = self.new_txn_id()
        self.add_history(acc, "Withdraw", amount, txn)
        self.save_data()
        self.print_receipt("WITHDRAWAL SUCCESSFUL", [
            f"Transaction ID    : {txn}",
            f"Amount withdrawn  : {money(amount)}",
            f"Remaining balance : {money(acc['balance'])}",
        ])

    def transfer(self, acc):
        print("\n--- TRANSFER MONEY ---")
        to_no = input("Enter receiver account number: ").strip()
        if to_no == acc["acc_no"]:
            print("You cannot transfer money to your own account.")
            return
        receiver = self.data["accounts"].get(to_no)
        if receiver is None:
            print("Receiver account not found.")
            return
        print("Receiver name:", mask_name(receiver["name"]))

        amount = ask_amount("Enter amount to transfer: ")
        if amount > TRANSFER_LIMIT:
            print(f"Transfer limit per transaction is {money(TRANSFER_LIMIT)}.")
            return
        if acc["balance"] - amount < MIN_BALANCE:
            print(f"Insufficient balance. Minimum balance of {money(MIN_BALANCE)} must be maintained.")
            print(f"Available balance: {money(acc['balance'])}")
            return

        if not ask_yes_no(f"Send {money(amount)} to {mask_name(receiver['name'])}? (y/n): "):
            print("Transfer cancelled.")
            return
        pin = input("Enter your PIN to confirm: ").strip()
        if not self.check_pin(acc, pin):
            print("Wrong PIN. Transfer cancelled.")
            return

        acc["balance"] -= amount
        receiver["balance"] += amount
        txn = self.new_txn_id()
        self.add_history(acc, "Transfer Out", amount, txn, f"To {to_no}")
        self.add_history(receiver, "Transfer In", amount, txn, f"From {acc['acc_no']}")
        self.save_data()
        self.print_receipt("TRANSFER SUCCESSFUL", [
            f"Transaction ID    : {txn}",
            f"To account        : {to_no}",
            f"Amount sent       : {money(amount)}",
            f"Remaining balance : {money(acc['balance'])}",
        ])

    @staticmethod
    def format_entry(t):
        note = f" | {t['note']}" if t.get("note") else ""
        return (f"{t['time']} | {t['id']:<9} | {t['type']:<12} | "
                f"{money(t['amount']):>13} | Bal: {money(t['balance']):>13}{note}")

    def mini_statement(self, acc):
        history = acc["history"][-5:]
        print("\n--- Last 5 Transactions ---")
        i = 0
        while i < len(history):
            print(self.format_entry(history[i]))
            i += 1

    def full_statement(self, acc):
        print(f"\n--- Full Statement: {acc['name']} ({acc['acc_no']}) ---")
        lines = []
        i = 0
        while i < len(acc["history"]):
            line = self.format_entry(acc["history"][i])
            print(line)
            lines.append(line)
            i += 1

        if ask_yes_no("\nSave this statement to a file? (y/n): "):
            path = os.path.join(BASE_DIR, f"statement_{acc['acc_no']}.txt")
            try:
                with open(path, "w") as f:
                    f.write(f"Statement for {acc['name']} ({acc['acc_no']})\n")
                    f.write(f"Generated on {now()}\n\n")
                    f.write("\n".join(lines) + "\n")
                print(f"Statement saved as {os.path.basename(path)}")
            except OSError:
                print("Could not save the statement file.")

    def account_details(self, acc):
        print("\n--- ACCOUNT DETAILS ---")
        left = DAILY_WITHDRAW_LIMIT - self.withdrawn_today(acc)
        print(f"Name               : {acc['name']}")
        print(f"Account number     : {acc['acc_no']}")
        print(f"Mobile             : {mask_mobile(acc['mobile'])}")
        print(f"Balance            : {money(acc['balance'])}")
        print(f"Opened on          : {acc['created']}")
        print(f"Withdraw left today: {money(left)}")
        print(f"Status             : {'Blocked' if acc['blocked'] else 'Active'}")

    def change_pin(self, acc):
        old = input("Enter old PIN: ").strip()
        if not self.check_pin(acc, old):
            print("Old PIN is incorrect.")
            return
        while True:
            new = ask_new_pin()
            if new != old:
                break
            print("New PIN cannot be the same as the old PIN.")
        confirm = input("Confirm new PIN: ").strip()
        if new == confirm:
            acc["pin_hash"] = hash_pin(new, acc["salt"])
            self.save_data()
            print("PIN changed successfully.")
        else:
            print("PINs do not match. PIN not changed.")

    # ---------- Menus ----------
    def session(self, acc):
        while True:
            print("\n1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Transfer Money")
            print("5. Mini Statement")
            print("6. Full Statement")
            print("7. Change PIN")
            print("8. Account Details")
            print("9. Logout")

            choice = input("Enter your choice (1-9): ").strip()

            if choice == "1":
                self.check_balance(acc)
            elif choice == "2":
                self.deposit(acc)
            elif choice == "3":
                self.withdraw(acc)
            elif choice == "4":
                self.transfer(acc)
            elif choice == "5":
                self.mini_statement(acc)
            elif choice == "6":
                self.full_statement(acc)
            elif choice == "7":
                self.change_pin(acc)
            elif choice == "8":
                self.account_details(acc)
            elif choice == "9":
                print("Logged out successfully.")
                break
            else:
                print("Invalid choice, please try again.")

    def run(self):
        print("=== ATM / BANKING SIMULATION SYSTEM ===")
        while True:
            print("\n1. Login")
            print("2. Create New Account")
            print("3. Exit")

            choice = input("Enter your choice (1-3): ").strip()

            if choice == "1":
                acc = self.login()
                if acc:
                    self.session(acc)
            elif choice == "2":
                self.create_account()
            elif choice == "3":
                print("Thank you for using our ATM. Goodbye!")
                break
            else:
                print("Invalid choice, please try again.")


if __name__ == "__main__":
    try:
        Bank().run()
    except EOFError:
        print("\nNo input received. Please run this program in a terminal or an")
        print("online compiler that allows typing input (stdin).")
    except KeyboardInterrupt:
        print("\nProgram stopped.")
