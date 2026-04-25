# ATM Banking System (Python)

A simple **ATM Banking System** made using Python.  
This project simulates common ATM operations like checking balance, depositing money, withdrawing money with a daily limit, transferring money between accounts, viewing a mini statement, and printing a receipt.

## Features
- Account login using **Account Number + PIN**
- **3 PIN attempts** (blocks login after 3 wrong attempts)
- Balance enquiry
- Cash deposit
- Cash withdrawal with **daily withdrawal limit**
- Money transfer between accounts
- Mini statement (shows last 5 transactions)
- Receipt printing (shows timestamp + balance)
- Transaction history stored per account during runtime

## Requirements
- Python 3.8+ (recommended)
- No external libraries required for the ATM program itself

## Project Files
- `atm_banking_system.py` → Main ATM program
- `make_pdf.py` → Generates a PDF containing the code + sample output (optional utility)

## How to Run
1. Save the program as `atm_banking_system.py`
2. Run:
   ```bash
   python atm_banking_system.py
   ```

## Demo Accounts (already inside code)
You can log in using:

| Account No | Name  | PIN  | Initial Balance |
|----------:|-------|------|----------------:|
| 1001      | Aarav | 1111 | ₹7500.00        |
| 1002      | Meera | 2222 | ₹12000.00       |

## Sample Output (example)
Your output will vary based on inputs, but it will look similar to:

```
ATM System Started.

1) Insert Card (Login)
2) Exit
Choose: 1
Enter Account Number: 1001
Enter 4-digit PIN: 1111
Login successful. Welcome, Aarav!

========== ATM TERMINAL ==========
1) Balance Enquiry
2) Cash Deposit
3) Cash Withdrawal
4) Transfer Money
5) Mini Statement (last 5)
6) Print Receipt
7) Logout
==================================
Select service: 1
Available Balance: ₹7500.00
...
```

## Notes
- Transaction data and withdrawal limit tracking are stored in memory, so restarting the program resets them.
- You can modify the `accounts` dictionary to add more users.

## License
This project is for learning/educational use.