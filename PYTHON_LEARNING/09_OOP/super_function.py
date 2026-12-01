# SUPER FUNCTION
# -Function used in a child class to call methods from a parent class (superclass). 
# -Allows you to extend the functionality of the inherited methods.  
# - In short we use the super function to reuse the constractor of a parent class. 
# - Within the child class, you could use the super function with the constractor to assign any attributes that all of its siblings have in common such as color in the example below
# When used within any other method such as describe () in the example below, you can extend the functionality of that method

#Example:

class Shape:
    def __init__(self, color, filled):
        self.color = color
        self.filled = filled
    
    def describe(self): #extend functionality
        print(f"It is {self.color} and {'filled' if self.filled else 'not filled'}")

class Circle(Shape):
    def __init__(self, color, filled, radius):
        super().__init__(color, filled)
        self.radius = radius
    
    def describe(self): #method overriding - if a child share a similar method with a parent, you will use the child's version and not the parent's
       print(f"It is a circle with an area of {3.14*self.radius*self.radius}") 
       super().describe() #extending the functionality of the describe method using super () function

class Square(Shape):
    def __init__(self, color, filled, width):
        super().__init__(color, filled)
        self.width = width
    
    def describe(self):
       print(f"It is a square with an area of {self.width*self.width}") 
       super().describe()


class Triangle(Shape):
    def __init__(self, color, filled, width, height):
        super().__init__(color, filled)
        self.width = width
        self.height = height
    
    def describe(self):
       print(f"It is triangle with an area of {self.width*self.height/2}") 
       super().describe()


circle = Circle("Red", "True", 5)
square = Square("Blue", "False", 6)
triangle = Triangle("White", "True", 4, 5)

print(circle.color)
print(circle.filled)
print(circle.radius)

print(square.color)
print(square.filled)
print(square.width)

print(triangle.color)
print(triangle.filled)
print(triangle.width)
print(triangle.height)

#Extend functionality
#circle.describe()
#square.describe()
#triangle.describe()

#method overriding
circle.describe()
square.describe()
triangle.describe()