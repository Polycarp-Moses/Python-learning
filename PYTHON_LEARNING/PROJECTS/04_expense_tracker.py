# EXPENSE TRACKER PROJECT

# Step 1: Expense class:
#       - has item
#       - has cost
#       - has category
# Step 2: Tracker actions
#       - Add item
#       - Show expenses
#       - Show total costs
#       - Save expenses
#       - Load expenses(when program starts)
# Step 3: Add Menu

class Expense:
    def __init__(self, item, cost, category):
        self.item = item
        self.cost = cost
        self.category = category
    
    def __str__(self):
        return (f"{self.item} ({self.category}): {self.cost:,.2f}")

class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def add_expense(self, item, cost, category):
        if cost <= 0:
            print("Item must have a cost")
        else:
            expense = Expense(item, cost, category)
            self.expenses.append(expense)

    def show_expenses(self):
        if self.expenses == []:
            print("No expenses yet")
        else:
            print("Your expenses:")
            for number, entry in enumerate(self.expenses, start = 1):
                print(f"{number}. {entry}")
    
    def total_spent(self):
        total = 0
        for expense in self.expenses:
            total = expense.cost + total
        return total 
    
    def save_expenses(self):
        with open ("expenses.txt", "w") as file:
            for expense in self.expenses:
                file.write(f"{expense.item},{expense.cost},{expense.category}\n")
    
    def load_expenses(self):
        try:
            with open("expenses.txt", "r") as file:
                for line in file:
                    parts = line.strip().split(",")
                    item = parts[0]
                    cost = float(parts[1])
                    category = parts[2]
                    expense = Expense(item, cost, category)
                    self.expenses.append(expense)
        except FileNotFoundError:
            pass

tracker = ExpenseTracker()
tracker.load_expenses()


while True:
    print("1. Add expense")
    print("2. Show expenses")
    print("3. Show total")
    print("4. Quit")

    your_choice = input("Enter your choice:")

    if your_choice == "1":
        try:
            item = input("Enter the item:")
            cost = float(input("Enter the cost:"))
            category = input("Enter the category:")
            tracker.add_expense(item, cost, category)
        except ValueError:
            print("Please enter a valid number")
    elif your_choice == "2":
       tracker.show_expenses()
    elif your_choice == "3":
        print(f"Total spent: {tracker.total_spent():,.2f}")
    elif your_choice == "4":
        tracker.save_expenses()
        print("Goodbye!")
        break
    else:
        print("Invalid choice")