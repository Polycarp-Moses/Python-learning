class Employee:
    def __init__(self, name):
        self.name = name

        def work(self):
            print(f"{self.name} is working")

class Teacher(Employee):
    def work(self):
        print(f"{self.name} is teaching")

class Driver(Employee):
    def work(self):
        print(f"{self.name} is driving")

class Cook(Employee):
    def work(self):
        print(f"{self.name} is cooking")

staff = [Teacher("Anna"), Driver("Tom"), Cook("Mary")]

for person in staff:
    person.work()