# STATIC METHODS IN PYTHON
# Static method =  a method that belongs to a class rather than any object from that class (instance). Usuaally used for general utility functions.

# Instance methods = best for operations on instances of the class (objects).  
# Static method = Best for utility functions that do not need access to class data. 

class Employee:
    def __init__(self, name, position):
        self.name = name
        self.position = position
    
   # this below here is an instance method. Each object that we will create from class Employee will have their own get_info method to return information about that object(name, position)

    def get_info(self): 
        return f"{self.name} = {self.position}"

# below here is a static method. We will not need to rely on any objects to use the static method. 

    @staticmethod
    def is_valid_position(position):
        valid_positions = ["Manager", "Cashier", "Janitor"]
        return position in valid_positions

# how to use the static method: (To do this, you only need to access the class. Unlike the instance methods, you don't even need to create any objects from that class nor call it)

print(Employee.is_valid_position("Cashier"))
print(Employee.is_valid_position("Teacher"))

# For instance methods, you access the objects then call the instance method:

employee1 = Employee("Manager", "Mutha")
employee2 = Employee("CEO", "Bobo")

print(employee1.get_info())
print(employee2.get_info())