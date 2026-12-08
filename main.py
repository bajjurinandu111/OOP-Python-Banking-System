
class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
        self.transactions=[]
    def deposit(self,amount):
        if amount>0:
            self.balance+=amount
            self.transactions.append(f"Deposited: {amount}")
            print("Deposit Successful!")
    def withdraw(self,amount):
        if 0 < amount<=self.balance:
            self.balance-=amount
            self.transactions.append(f"Withdrawn: {amount}")
            print("Withdrawal Successful!")
        else:
            print("Insufficient Balance!")
    def display(self):
        print("Account Holder:",self.name)
        print("Balance:",self.balance)
    def transaction_history(self):
        print("\nTransaction History:")
        for transaction in self.transactions:
            print(transaction)
account = BankAccount("Nandu",5000)
account.deposit(1000)
account.withdraw(500)
account.display()
account.transaction_history()
