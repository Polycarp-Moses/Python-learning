# BANK ACCOUNT PROJECT

# Step 2: Account class 
#       - has an owner(a name) 
#       - has a balance (money in the account) 
# Step 3: Account actions
#       - deposit(amount): add money to the balance
#       - withdraw(amount): take money out of the balance
# Step 4: Rules
#       - an amount must be greater than zero
#       - cannot withdraw more than the balance
# Step 5: SavingsAccount(child of account)
#   - adds interest to the balance.

#Step 6: Print the account nicely.

class Account:

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    
    def deposit(self,deposit_amount):
        if deposit_amount > 0:
             self.balance += deposit_amount
        else:
             print("Deposit must be greater than zero")
           
    
    def withdraw(self, withdraw_amount):
        if withdraw_amount <= 0:
            print("Withdrawal must be greater than zero")
            
        elif withdraw_amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= withdraw_amount
            
    def __str__(self):
        return f"{self.owner}'s account: {self.balance}"

class SavingsAccount(Account):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance *self.interest_rate
        self.balance += interest

savings = SavingsAccount("Anna", 10000, 0.05)
print(savings.owner)
print(savings.balance)
print(savings.interest_rate)
savings.deposit(500)
print(savings.balance)
savings.add_interest()
print(savings.balance)

print(savings)

# account1 = Account("Moses", 25000000)
# print(account1.owner)
# print(account1.balance)
# account1.deposit(-500)
# print(account1.balance)
# account1.withdraw(500000)
# print(account1.balance)