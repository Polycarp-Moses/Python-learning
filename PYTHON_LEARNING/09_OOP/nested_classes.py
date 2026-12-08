# NESTED CLASSES
# A class defined within another class
    # class Outer:
        # class Inner:

# Benefits:
    # 1. Allows you to logically group classes that are closely related.
    # 2. Encapsulates private details that aren't relevant outside of the outer class.
    # 3. Keeps the namespace clean; reduces the possibility of naming conflicts.

# We can have two classes with the same names as long as they have different scopes as in the example below:
class Company:
    class Employee:
        print("This is the first class")

class Nonprofit:
    class Employee:
        print("This is the second class")

# create Employee objects that belong to Company objects:
class Company: # outer class
    class Employee: # this is the inner class. It saves a name and position, and can describe itself. 
        def __init__(self, name, position):
            self.name = name
            self.position = position

        def get_details(self):
            return f"{self.name}, {self.position}"
    
    def __init__(self, company_name): #company class constructor. The company saves its name and an empty list of employees
        self.company_name = company_name
        self.employees = []
    
    def add_employees(self, name, position):
        new_employee = self.Employee(name, position) #This is the key line. It means "use my Employee class to make a new employee".
        self.employees.append(new_employee)

    def list_employees(self): # goes through the list and returns one sentence per employee
        return [employee.get_details() for employee in self.employees]

company1 = Company("Krusty Krab")
company2 = Company("Hulu")

company1.add_employees("Eugene", "Manager")
company1.add_employees("Moses", "CEO")
company1.add_employees("Spongebob", "Cashier")

company2.add_employees("Justin", "Accountant")
company2.add_employees("Karen", "HR")

for employee in company1.list_employees():
    print(employee)

for employee in company2.list_employees():
    print(employee)