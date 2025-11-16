class Account:
    def __init__(self, account_no, owner, balance=0):
        self.account_no=account_no
        self.owner=owner
        self.balance=balance
    
    def diposit(self,amount):
        if amount>0:
            self.balance+=amount
            print(f"Deposited {amount}. The available balance is: {self.balance}")
        else:
            print("Deposit amount should be in positive")

    def withdraw(self,amount):
        if 0 < amount <= self.balance:
            self.balance-=amount
            print(f"Withdrew {amount}. Remaining Balance: {self.balance}")
        else:
            print("Insufficient balalnce or Worng amount")
    
    def display_balance(self):
        print(f"Account balance: {self.owner}, Balance: {self.balance}")

acc1= Account("ICICI12345","Manish",500)

acc1.display_balance
acc1.diposit(500)
acc1.withdraw(800)
acc1.withdraw(800)