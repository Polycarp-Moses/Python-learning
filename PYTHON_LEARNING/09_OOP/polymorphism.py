# POLYMORPHISM
# It is a programming concept. 
# It is a Greek word that means to "have many forms or faces" 
# Poly = Many; Morphe = Form
# In programming, an object can take one of many forms
# Two ways to achieve polymorphism:
#   1. Inheritance = an object could be treated of    the same way as a parent class
#   2. "Duck typing" = an object must have necessary attributes/methods.

#MY SIMPLE VERSION:
# POLYMORPHISM = many forms
# Different objects respond to the SAME command in their OWN way.
# e.g. dog.speak() -> Woof! cat.speak() -> Meow
# Why its useful: I can treat many different objects the same way,for example in a loop, without checking what each one is. 
# That is, because every object understands the same command, you can handle them all together without checking what each one is:

# animals = [Dog("Scooby", Cat("Garfield"), Mouse("Mickey"))]
# for animal in animals:
#       animal.speak()

# The loop above doesn't care which animal it has. It just says "speak" and each one does its own thing. Without polymorphism, you would need an if statement for every animal type. 
#Two ways to achieve it:
# 1. Inheritance - a child can be used wherever its parent is expected/an object can be treated as its parent type. (a dog is an Animal, so anywhere the program expects an Animal, a Dog works).
# 2. Duck typing - Python doesn't check the class, it only checks that the object has the method I need. ("If it quacks like a duck")

# In short: Same command, different behavior depending on the object. 


from abc import ABC, abstractmethod

class Shape:
    
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return 3.14 * self.radius ** 2

class Square(Shape):
    def __init__(self, side):
        self.side = side
    
    def area(self):
        return self.side ** 2
    
class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height
    
    def area(self):
        return self.base * self.height * 0.5 

#create a class thats completely unrelated to Shapes-Pizza below has 3 forms, a pizza, a circle, and a shape

class Pizza(Circle):
    def __init__(self, topping, radius):
        super().__init__(radius)
        self.topping = topping

#create a list of shapes with the objects -circle(), triangle() and square() - they have one thing in common: they are all shapes. So each of these objects have two forms). Then  pass the arguments. 

shapes = [Circle(4), Square(5), Triangle(6, 7), Pizza("pepperoni", 15)]

# create a loop to iterate through the shapes

for shape in shapes:
    print(shape.area())