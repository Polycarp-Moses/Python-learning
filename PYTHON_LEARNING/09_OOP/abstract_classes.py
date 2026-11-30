# ABSTRACT CLASSES IN PYTHON

# Abstract class: A class that cannot be instantiated on its own; Meant to be subclassed. They are meant to be parents to children classes. To instantiate means to create an object from a class; so you cannot create an object directly from an abstract class. 
# They contanin abstract methods, which are declared but have no implementation. 
# Benefits: 1) Prevents instantiation of the class itself. 2) Requires children to use inherited abstract methods. 
# To work with abstract classes, you have to import "abc" (abstract base classes) from "ABC" (abstract base class), as well as abstractmethod. 

# IN SIMPLE TERMS:
# - An abstract class is like a JOB DESCRIPTION. It says what a child class must have, but you can't create an object from it directly. You can only create objects from child classes that follow it. 
# An abstract method = is a "must do" item with no code inside (just pass). Every child MUST write its own version of it. 

#Example:
# In the example below, class Vehicle is an abstract class; we inherit from (ABC). This means that neither ourselves or any other developer can create a Vehicle object because we have made our Vehicle an abstract class. Also, we can add some abstract methods (abstractmethod), which will be inherited by the children of abstract class Vehicle. To declare an abstract method, we use a decorator (@abstractmethod). Then we declare the abstract methods but we don't define them - we will define them in each of the children classes that inherit from Vehicle. 

from abc import ABC, abstractmethod

class Vehicle(ABC):
    
    @abstractmethod
    def go(self):
        pass

    @abstractmethod
    def stop(self):
        pass

#vehicle = Vehicle() # this will not work because you can't instatiate an abstract class. Instead create some children classes to inherit from the abstract class above. The children classes must include the methods you created in the abstract class(e.g. def go and def stop)

class Car(Vehicle):
    
    def go(self):
        print("You drive the car")
    
    def stop(self):
        print("You stop the car")

car = Car()

car.go()
car.stop()

class Motorcycle(Vehicle):

    def go(self):
        print("You ride the motorcycle")
    
    def stop(self):
        print("You stop the motorcycle")

motorcycle = Motorcycle()

motorcycle.go()
motorcycle.stop()

class Boat(Vehicle):

    def go(self):
        print("You sail the boat")

    def stop(self):
        print("You anchor the boat")

boat = Boat()

boat.go()
boat.stop()

 
