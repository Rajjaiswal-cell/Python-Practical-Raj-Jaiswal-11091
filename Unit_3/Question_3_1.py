# Name: Raj Jaiswal
# Roll Number: 11091
# Unit: 3
# Question Number: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_number, owner, opening_balance=0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6 to 12 digits.")
        self._account_number = account_number  # Protected attribute
        self.owner = owner
        self.__balance = float(opening_balance)  # Private balance
        self.transactions = []
        BankAccount.total_accounts += 1
        self.transactions.append(f"Account opened with Rs. {self.__balance:.2f}")

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 12

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = new_rate

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.__balance += amount
        self.transactions.append(f"Deposited Rs. {amount:.2f}")
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance. Overdraft is not allowed.")
        else:
            self.__balance -= amount
            self.transactions.append(f"Withdrew Rs. {amount:.2f}")
            print("Withdrawal successful.")

    def transfer(self, other, amount):
        if amount <= 0 or amount > self.__balance:
            print("Invalid amount or insufficient balance.")
            return
        self.__balance -= amount
        other.__balance += amount
        self.transactions.append(f"Transferred Rs. {amount:.2f} to {other.owner}")
        other.transactions.append(f"Received Rs. {amount:.2f} from {self.owner}")
        print("Transfer successful.")

    def show_details(self):
        print(f"Account: {self._account_number} | Owner: {self.owner} | Balance: Rs. {self.__balance:.2f}")
        print("Transactions:", self.transactions)


accounts = {}

while True:
    print("\n1 Create account  2 Deposit  3 Withdraw  4 Transfer")
    print("5 Show account  6 Update interest rate  7 Total accounts  0 Exit")
    choice = input("Choose: ")

    if choice == "1":
        number = input("Account number (6-12 digits): ")
        owner = input("Owner name: ")
        try:
            balance = float(input("Opening balance: "))
            account = BankAccount(number, owner, balance)
            accounts[number] = account
            print("Account created.")
        except ValueError as error:
            print("Error:", error)
    elif choice in {"2", "3", "5"}:
        number = input("Account number: ")
        account = accounts.get(number)
        if not account:
            print("Account not found.")
            continue
        if choice == "2":
            account.deposit(float(input("Amount: ")))
        elif choice == "3":
            account.withdraw(float(input("Amount: ")))
        else:
            account.show_details()
    elif choice == "4":
        source = accounts.get(input("From account number: "))
        destination = accounts.get(input("To account number: "))
        amount = float(input("Amount: "))
        if source and destination:
            source.transfer(destination, amount)
        else:
            print("One or both accounts not found.")
    elif choice == "6":
        try:
            BankAccount.update_interest_rate(float(input("New annual interest rate (%): ")))
            print("Interest rate updated to", BankAccount.interest_rate, "%")
        except ValueError as error:
            print("Error:", error)
    elif choice == "7":
        print("Total accounts created:", BankAccount.total_accounts)
    elif choice == "0":
        break
    else:
        print("Invalid choice.")
