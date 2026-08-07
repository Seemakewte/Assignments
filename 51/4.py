'''
No 4:
1. Bank Account Management
Objective: Create a program to manage bank accounts and handle exceptions for insufficient balance and negative deposit amounts.

Details:
Create a BankAccount class with fields for accountNumber, accountHolder, and balance.
Define two custom exceptions:
InsufficientBalanceException for withdrawal amounts exceeding the balance.
NegativeDepositException for deposits with negative amounts.
Include methods for deposit(double amount) and withdraw(double amount) that throw the respective exceptions.
In the main method, demonstrate various cases like successful transactions, insufficient balance, and invalid deposits.
'''

class InsufficientBalanceException(Exception):
    pass
class NegativeDepositException(Exception):
    pass

class BankAccount:
    def __init__(self, accountNumber, accountHolder, balance):
        self.accountNumber = accountNumber
        self.accountHolder = accountHolder
        self.balance = balance

    def deposit(self, amount):
        if amount < 0:
            raise NegativeDepositException("Deposit amount cannot be negative.")
        self.balance += amount
        print(f"Deposited: {amount}. New balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientBalanceException("Insufficient balance for withdrawal.")
        self.balance -= amount
        print(f"Withdrew: {amount}. New balance: {self.balance}")
        

accountNumber = input("Enter account number: ")
accountHolder = input("Enter account holder name: ")
initialBalance = float(input("Enter initial balance: "))

account = BankAccount(accountNumber, accountHolder, initialBalance)

try:
    amount = float(input("Enter Deposit Amount: "))
    account.deposit(amount)
except NegativeDepositException as e:
    print("NegativeDepositException:", e)

# Withdraw
try:
    amount = float(input("Enter Withdrawal Amount: "))
    account.withdraw(amount)
except InsufficientBalanceException as e:
    print("InsufficientBalanceException:", e)