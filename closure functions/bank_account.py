def bank_account(initial_bal):
    balance = initial_bal
    
    def deposit(amount):
        nonlocal balance
        balance += amount
        print(f"Deposit Amount:{amount}")
        
    def withdraw(amount):
        nonlocal balance
        if amount <= balance:
            balance -= amount
        else:
            print("Insifficient Balance")
        print(f"Withdraw Amount:{amount}")
        
    def check_balance():
        print(f"Balance Amount:{balance}")
        
    return deposit,withdraw,check_balance

deposit,withdraw,check_balance = bank_account(10000)

deposit(5000)
withdraw(6000)
check_balance()
