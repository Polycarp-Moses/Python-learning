#Challenge: Employee Manager
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def describe(self):
        print(f"{self.name} earns {self.salary}")

class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department        
    
    def describe(self):
        print(f"{self.name} manages {self.department}")
        super().describe()

manager1 = Manager("Anna", 50000, "sales")
manager2 = Manager("Tom", 70000, "IT")

manager1.describe()
manager2.describe()