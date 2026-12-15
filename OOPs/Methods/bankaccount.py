"""
BankAccount Class
Create a BankAccount class with:
    State:account_holder,balance
    Instance Method:
        deposit(amount)
        display_balance()
Task:Deposit money and dsiplay the updated balance.
"""

class BankAccount():
    balance = 10000
    
    def state(self):
        self.account_holder = input("Enter the Account Holder Name:")
        self.balance = self.balance
        self.amount = int(input("Enter the amount to deposit:"))
        
    def display_balance(self):
        if self.amount > 0:
            self.balance += self.amount
        elif self.amount == 0:
            print("Invalid amount to Deposit")
        else:
            print("Invalid amount to Deposit")
        print(f"The Balance in account of {self.account_holder} is {self.balance}")

holder1 = BankAccount()
holder1.state()
holder1.display_balance()
