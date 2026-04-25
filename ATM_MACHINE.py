from datetime import datetime

# -------------------- DATA --------------------
accounts = {
    "1001": {"name": "Aarav", "pin": "1111", "balance": 7500.0},
    "1002": {"name": "Meera", "pin": "2222", "balance": 12000.0}
}

DAILY_WITHDRAW_LIMIT = 8000.0
withdrawn_today = {}          # account_no -> amount withdrawn today
transactions = {}             # account_no -> list of strings


# -------------------- HELPERS --------------------
def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def log_txn(acc_no, message):
    transactions.setdefault(acc_no, [])
    transactions[acc_no].append(f"[{now()}] {message}")


def show_menu():
    print("\n========== ATM TERMINAL ==========")
    print("1) Balance Enquiry")
    print("2) Cash Deposit")
    print("3) Cash Withdrawal")
    print("4) Transfer Money")
    print("5) Mini Statement (last 5)")
    print("6) Print Receipt")
    print("7) Logout")
    print("==================================")


def get_float(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        return None


# -------------------- OPERATIONS --------------------
def balance_enquiry(acc_no):
    bal = accounts[acc_no]["balance"]
    print(f"Available Balance: ₹{bal:.2f}")


def cash_deposit(acc_no):
    amount = get_float("Enter deposit amount (₹): ")
    if amount is None or amount <= 0:
        print("Invalid amount. Deposit cancelled.")
        return

    accounts[acc_no]["balance"] += amount
    log_txn(acc_no, f"Deposited ₹{amount:.2f}")
    print(f"Deposit successful. New Balance: ₹{accounts[acc_no]['balance']:.2f}")


def cash_withdrawal(acc_no):
    amount = get_float("Enter withdrawal amount (₹): ")
    if amount is None or amount <= 0:
        print("Invalid amount. Withdrawal cancelled.")
        return

    # daily limit tracking
    used = withdrawn_today.get(acc_no, 0.0)
    if used + amount > DAILY_WITHDRAW_LIMIT:
        print(f"Daily withdraw limit exceeded! Limit: ₹{DAILY_WITHDRAW_LIMIT:.2f}, Used: ₹{used:.2f}")
        return

    if amount > accounts[acc_no]["balance"]:
        print("Insufficient funds.")
        return

    accounts[acc_no]["balance"] -= amount
    withdrawn_today[acc_no] = used + amount
    log_txn(acc_no, f"Withdrew ₹{amount:.2f} (Today used: ₹{withdrawn_today[acc_no]:.2f})")
    print(f"Please collect your cash: ₹{amount:.2f}")
    print(f"Remaining Balance: ₹{accounts[acc_no]['balance']:.2f}")


def transfer_money(acc_no):
    to_acc = input("Enter receiver account number: ").strip()
    if to_acc not in accounts:
        print("Receiver account not found.")
        return
    if to_acc == acc_no:
        print("Cannot transfer to the same account.")
        return

    amount = get_float("Enter transfer amount (₹): ")
    if amount is None or amount <= 0:
        print("Invalid amount. Transfer cancelled.")
        return

    if amount > accounts[acc_no]["balance"]:
        print("Insufficient funds for transfer.")
        return

    accounts[acc_no]["balance"] -= amount
    accounts[to_acc]["balance"] += amount

    log_txn(acc_no, f"Transferred ₹{amount:.2f} to A/C {to_acc}")
    log_txn(to_acc, f"Received ₹{amount:.2f} from A/C {acc_no}")

    print(f"Transfer successful to {accounts[to_acc]['name']} (A/C {to_acc}).")
    print(f"Your new balance: ₹{accounts[acc_no]['balance']:.2f}")


def mini_statement(acc_no):
    print("\n----- MINI STATEMENT (Last 5) -----")
    last = transactions.get(acc_no, [])[-5:]
    if not last:
        print("No transactions yet.")
    else:
        for i, t in enumerate(last, start=1):
            print(f"{i}. {t}")
    print("-----------------------------------")


def print_receipt(acc_no):
    print("\n=========== RECEIPT ===========")
    print(f"Account : {acc_no}")
    print(f"Name    : {accounts[acc_no]['name']}")
    print(f"Time    : {now()}")
    print(f"Balance : ₹{accounts[acc_no]['balance']:.2f}")
    print("Thank you for using our ATM.")
    print("===============================")


# -------------------- LOGIN & MAIN LOOP --------------------
def login():
    acc_no = input("Enter Account Number: ").strip()
    if acc_no not in accounts:
        print("Account not found.")
        return None

    for attempt in range(1, 4):  # 3 attempts
        pin = input("Enter 4-digit PIN: ").strip()
        if pin == accounts[acc_no]["pin"]:
            print(f"Login successful. Welcome, {accounts[acc_no]['name']}!")
            log_txn(acc_no, "Logged in")
            return acc_no
        else:
            print(f"Wrong PIN. Attempts left: {3 - attempt}")

    print("Too many wrong attempts. Card temporarily blocked.")
    log_txn(acc_no, "Login failed (blocked after 3 wrong PIN attempts)")
    return None


def main():
    print("ATM System Started.")
    while True:
        print("\n1) Insert Card (Login)")
        print("2) Exit")
        start = input("Choose: ").strip()

        if start == "2":
            print("ATM shutting down. Goodbye.")
            break
        if start != "1":
            print("Invalid option.")
            continue

        acc_no = login()
        if not acc_no:
            continue

        while True:
            show_menu()
            choice = input("Select service: ").strip()

            if choice == "1":
                balance_enquiry(acc_no)
            elif choice == "2":
                cash_deposit(acc_no)
            elif choice == "3":
                cash_withdrawal(acc_no)
            elif choice == "4":
                transfer_money(acc_no)
            elif choice == "5":
                mini_statement(acc_no)
            elif choice == "6":
                print_receipt(acc_no)
            elif choice == "7":
                log_txn(acc_no, "Logged out")
                print("Logged out successfully.")
                break
            else:
                print("Invalid selection. Try again.")


if __name__ == "__main__":
    main()