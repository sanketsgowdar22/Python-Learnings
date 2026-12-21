"""
1.
A bank wants to manage customer accounts. The base Account class stores account number and balance with deposit/withdraw methods.
A SavingsAccount subclass adds an interest rate. 
Question: Write a program to deposit money into a savings account and then calculate interest earned after 1 year.
"""

class Account:
    def __init__(self):
        self.account_number = int(input("Enter your Bank Account Number:"))
        self.balance  = float(input("Enter the balance amount:"))
    
    def deposit(self,deposit_amount):
        if deposit_amount <= 0:
            return f"Invalid Amount"
        else:
            self.balance += deposit_amount
            
        return self.balance
            
    def withdraw(self,withdraw_amount):
        if withdraw_amount > self.balance:
            return f"Amount Greater than the balance"
        elif withdraw_amount == 0:
            self.balance -= withdraw_amount
            return f"Balance will be zero"
        else:
            self.balance -= withdraw_amount
            return f"Balance will be {self.balance}"
        
class SavingsAccount(Account):
    
    # def deposit(self,deposit_amount):
    #     if deposit_amount <= 0:
    #         return f"Invalid Amount"
    #     else:
    #         self.balance += deposit_amount
            
    #     return self.balance
    
    def deposit(self, deposit_amount):
        super().deposit(deposit_amount)
        return self.balance
    
    def calculate_interest(self,interest_rate,year):
        if self.balance > 0:
            return f"{(self.balance * interest_rate * year)/100}"
        else:
            return f"Invalid Balance"
        
s1 = SavingsAccount()
print(s1.deposit(10000))
print(s1.withdraw(5000))
print(s1.calculate_interest(5,1))
