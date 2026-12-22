"""
1.	Aarav opens a basic bank account. Later, he upgrades to a savings account, and finally to a premium savings account with extra perks.
Inheritance Chain: BankAccount → SavingsAccount → PremiumSavingsAccount
Class Method: Count how many accounts have been created across all levels.
Static Method: Validate if an interest rate is between 0–10%.
Question: Write classes to simulate this hierarchy. Each time an account is created, the class method should increment the counter. Test the static method by passing valid and invalid interest rates.

"""

class BankAccount:
    account_count = 0

    def __init__(self, name):
        self.name = name
        BankAccount.increment_count()

    @classmethod
    def increment_count(cls):
        BankAccount.account_count += 1

    @classmethod
    def display_count(cls):
        print(f"Total accounts created: {BankAccount.account_count}")


class SavingsAccount(BankAccount):
    def __init__(self, name, interest_rate):
        super().__init__(name)
        self.interest_rate = interest_rate


class PremiumSavingsAccount(SavingsAccount):
    def __init__(self, name, interest_rate, perks):
        super().__init__(name, interest_rate)
        self.perks = perks

    @staticmethod
    def validate_interest(rate):
        if 0 <= rate <= 10:
            return True
        else:
            return False


# Creating accounts
account1 = BankAccount("Aarav")
account2 = SavingsAccount("Aarav", 5)
account3 = PremiumSavingsAccount("Aarav", 8, "Airport Lounge Access")

# Display account count
# print(BankAccount.display_count())
# print(PremiumSavingsAccount.display_count())

# Testing static method
print("Interest rate 5%:", PremiumSavingsAccount.validate_interest(5))
print("Interest rate 12%:", PremiumSavingsAccount.validate_interest(12))
print("Interest rate 0%:", PremiumSavingsAccount.validate_interest(0))
print("Interest rate 10%:", PremiumSavingsAccount.validate_interest(10))
