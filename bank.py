class Transaction:
    def __init__(self,amount,transaction_type):
        self.amount = amount
        self.transaction_type = transaction_type

class BankAccount:
    def __init__(self,account_number,account_holder,balance=0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance
        self.transactions = []
    
    def deposit(self,amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append(Transaction(amount,"Deposit"))
            print(f"Deposited {amount}. New balance: {self.balance}")
        else:
            print("Deposit amount must be positive.")
    
    def withdraw(self,amount):
        if amount > 0:
            if self.balance >= amount:
                self.balance -= amount
                self.transactions.append(Transaction(amount,"Withdrawal"))
                print(f"Withdrew {amount}. New balance: {self.balance}")
            else:
                print("Insufficient funds.")
        else:
            print("Withdrawal amount must be positive.")
    
    def display_transactions(self):
        print('\n Transaction History:')
        for transaction in self.transactions:
            print(f"{transaction.transaction_type}: {transaction.amount}")
    
    def display_balance(self):
        print(f"Current balance: {self.balance}")



class Bank:
    def __init__(self,name):
        self.name = name
        self.accounts = {}

    def create_account(self,account_number,account_holder,initial_balance=0):
        if account_number not in self.accounts:
            self.accounts[account_number] = BankAccount(account_number,account_holder,initial_balance)
            print(f"Account created for {account_holder} with account number {account_number}.")
        else:
            print("Account number already exists.") 

    def get_account(self,account_number):
        return self.accounts.get(account_number)


bank = Bank("Meezan Bank")

#create account
saqib_account = bank.create_account("10001","Saqib",1000)
hassam_account = bank.create_account('10002',"Hassam",500)

#Access accounts
saqib_account = bank.get_account("10001")
hassam_account = bank.get_account("10002")

#Perform transactions
saqib_account.deposit(500)
hassam_account.withdraw(200)

saqib_account.display_transactions()
hassam_account.display_transactions()

saqib_account.display_balance()
hassam_account.display_balance()
