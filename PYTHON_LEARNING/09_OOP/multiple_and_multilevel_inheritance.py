#MULTIPLE AND MULTILEVEL INHERITANCE

#Multiple inheritance - this is when a child class inherits from more than one parent class. For example: C(A,B) - class C inherits from both A and B. In python, you can have more than one parent.

#Multilevel inheritance - inherit from a parent which inherits from another parent. Example: C(b) <- B(A) <- A

#One-line difference to remember: 
# -> Multiple: one child, two parents side by side; C(A,B) 
# -> Multilevel: a chain; grandparent -> parent -> child; C(B), B(A)

#Multiple Inheritance:

    # In the example below, Rabbit, Hawk and Fish are going to be children classes while Prey and Predator will be parents. Fish class will inherit from both Prey class and Predatory class

class Prey:
    def flee(self):
        print("This animal is fleeing")

class Predator:
    def hunt(self):
        print("This animal is hunting")

class Rabbit(Prey):
    pass

class Hawk(Predator):
    pass

class Fish(Prey, Predator):
    pass

rabbit = Rabbit()
hawk = Hawk()
fish = Fish()

rabbit.flee()
hawk.hunt()
fish.hunt()
fish.flee()

# With multilevel inheritance, a parent can inherit from another parent. 
# In the example below, Prey and Predator are parents which also inherit from another parent(Animal) and 
# Rabbit, Hawk and Fish inherit from Prey and/or Predator.
# So the children also get everything from Animal, even though they don't write anything themselves.  

class Animal:

    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating")
    def sleep(self):
        print(f"{self.name} is sleeping")

class Prey(Animal):
    def flee(self):
        print(f"{self.name} is fleeing")

class Predator(Animal):
    def hunt(self):
        print(f"{self.name} is hunting")

class Rabbit(Prey):
    pass

class Hawk(Predator):
    pass

class Fish(Prey, Predator):
    pass

rabbit = Rabbit("Bugs")
hawk = Hawk("Tony")
fish = Fish("Nemo")

rabbit.eat()
rabbit.sleep()
fish.eat()
fish.sleep()
fish.flee()
fish.hunt()
hawk.eat()
hawk.sleep()