# COMPOSITION IN PYTHON
# Composition - the composed object directly owns its components, which cannot exist independently 
# "owns-a" relationship (aggregation was "has-a")
# One object owns other objects inside it, and those parts cannot exist on their own. If the whole is gone, the parts are gone too. 
# e.g. a house and its rooms. Delete the house and the rooms are gone. 
# How: the whole CREATES its parts inside its own __init__

# Difference between Aggregation and Composition in the code:
    # Aggregation - the parts were made outside and passed in: library.add_book(book1). They survive if the whole is deleted 
    # Composition - the part is made inside the whole's __init_: self.engine = Engine(horsepower). It does not survive without it. 

# Example:

class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower

class Wheel:
    def __init__(self, size):
        self. size = size

class Car:
    def __init__(self, make, model, horsepower, wheel_size):
        self.make = make
        self.model = model
        self.engine = Engine(horsepower) #composition
        self.wheels = [Wheel(wheel_size) for wheel in range(4)] # composition through list comprehension that creats 4 wheel objects 

    def display_car(self):
        return f"{self.make} {self.model} {self.engine.horsepower}(hp) {self.wheels[0].size}inches"

car1 = Car(make = "Toyota", model = "Allion", horsepower = 150, wheel_size = 18)
car2 = Car(make = "Audi", model = "A6 Allroad", horsepower = 300, wheel_size = 20)

print(car1.display_car())
print(car2.display_car())