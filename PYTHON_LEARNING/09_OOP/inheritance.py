#INHERITANCE IN PYTHON
#Inheritance allows a class to inherit attributes and methods from another class. It helps with code reusability and extensibility. 
# E.g how a child can inherit traits from their parent - class Child(Parent)
# Syntanx:
class Father:
    height = 182
    color = "pink"

class Son(Father): 
    pass

#for a child class to inherit the attributes and methods of the parent class, after the class name of the inheritor/child class (class Son), you add an inheritance list with a set of parenthensis, then list then name of the class we are inheriting from/the parent class (Father).

#Example:
class Animal:
    def __init__(self, name):
        self.name = name
        self.is_alive = True
    
    def eat(self):
        print(f"{self.name} is eating")
    
    def sleep(self):
        print(f"{self.name} is sleeping")

class Dog(Animal):
    pass

class Cat(Animal):
    pass

class Mouse(Animal):
    pass

dog = Dog("Scooby")
cat = Cat("Garfield")
mouse = Mouse("Mickey")

print(dog.name)
print(dog.is_alive)
dog.eat()
dog.sleep()
cat.eat()
cat.sleep()
mouse.eat()
mouse.sleep()

#In the example above, even though the children classes(Dog, Cat, Mouse) are empty, we are still inheriting the attributes and methods from the parent class(Class Animal). "Pass" here means "do nothing extra"

#Children classes can have their own attributes and methods that are different from one another
# Please note: Dog, Cat and Mouse are defined again below here with speak() - Also, objects made BEFORE this point still use the old classes, so we create new ones below.
class Dog(Animal):
    def speak(self):
        print("Woof!")

class Cat(Animal):
    def speak(self):
        print("Meow!")

class Mouse(Animal):
    def speak(self):
        print("Squeek")

dog = Dog("Scooby")
cat = Cat("Garfield")
mouse = Mouse("Mickey")

dog.speak()
cat.speak()
mouse.speak()
