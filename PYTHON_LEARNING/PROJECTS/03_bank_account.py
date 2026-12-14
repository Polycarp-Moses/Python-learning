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
        self.history = []
    
    def deposit(self,deposit_amount):
        
        if deposit_amount > 0:
            self.balance += deposit_amount
            self.history.append(f"Deposited {deposit_amount:,.2f}") 
        else:
            print("Deposit must be greater than zero")
      
    
    def withdraw(self, withdraw_amount):
        if withdraw_amount <= 0:
            print("Withdrawal must be greater than zero")
            
        elif withdraw_amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= withdraw_amount

            self.history.append(f"Withdrawn {withdraw_amount:,.2f}") 
            
    def __str__(self):
        return f"{self.owner}'s account: {self.balance:,.2f}"
    
    def show_history(self):
        if not self.history:
            print("No transactions yet")
        else: 
            print("Transaction history:")

            for number, entry in enumerate(self.history, start=1):
                print(f"{number}. {entry}")
    
    
class SavingsAccount(Account):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance *self.interest_rate
        self.balance += interest

# savings = SavingsAccount("Anna", 10000, 0.05)
# print(savings.owner)
# print(savings.balance)
# print(savings.interest_rate)
# savings.deposit(500)
# print(savings.balance)
# savings.add_interest()
# print(savings.balance)
# print(savings)
# account1 = Account("Moses", 25000000)
# print(account1)
# print(account1.owner)
# print(account1.balance)
# account1.deposit(-500)
# print(account1.balance)
# account1.withdraw(500000)
# print(account1.balance)

account2 = Account("Mercy", 50000)

while True:
    print("1. Check balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. View history")
    print("5. Quit")

    your_choice = input("Enter your choice: ")

    if your_choice == "1":
        print(f"Your account balance is: {account2.balance:,.2f}")
    elif your_choice == "2":
        try:
            deposit = float(input("Enter amount to deposit: "))
            account2.deposit(deposit)
            print(f"Your balance is: {account2.balance:,.2f}")
        except ValueError:
            print("Please enter a valid number")
    elif your_choice == "3":
        try:
            withdraw = float(input("Enter amount to withdraw: "))
            account2.withdraw(withdraw)
            print(f"Your balance is: {account2.balance:,.2f}")
        except ValueError:
            print("Please enter a valid number")
    elif your_choice == "4":
        account2.show_history()
    elif your_choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")