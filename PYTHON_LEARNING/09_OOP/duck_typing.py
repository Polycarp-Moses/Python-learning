# DUCK TYPING
# Duck typing is anothere way to achieve polymorphism besides inheritance.
# Object must have the minimum necessary attributes/methods
# "If it looks like a duck and quacks like a duck, it must me a duck"
#As long as an object resembles another, it could also be treated as of that type. 

#MY SIMPLE VERSION:
# Duck typing says the parent class isn't needed.
# Python doesn't ask "what class are you?" It only asks "can you do what I need?"
# Python does't check what class an object is. It only checks that the object has the method or attribute you are using. 
# If an object has the method you are calling, it's good enough.
# For example:
class Dog:
    def speak(self):
        print("Woof")

class Car:
    def speak(self):
        print("Honk!")
    
for thing in [Dog(), Car()]:
    thing.speak()

# In the example above, Dog and Car have no parent in common (a car isn't an animal), yet the loop works because both have "speak()". Python only checks that the method exists when it runs the line. 

# The rule of duck typing is: every object must have the attributes and methods the code uses. That matches the tutor's line, "object must have the minimum necessary attributes/methods"
# If an object  is missing the method, you get an AttributeError. 
#Inheritance vs duck typing:
# - inheritance = objects share a parent, so they share its methods.
# - duck typing = objects share only the the method name. No parent needed. 

class Animal:
    alive = True # attribute

class Dog(Animal):
   def speak(self):
       print("Wolf!") 

class Cat(Animal):
    def speak(self):
        print("Meow!")

# add a class that has nothing to do with animals. If we add the methods and attributes we are calling, it becomes good enough 

class Car:

    alive = False

    def speak(self):
        print("Honk!")

animals = [Dog(), Cat(), Car()]

for animal in animals:
    animal.speak()
    print(animal.alive)
