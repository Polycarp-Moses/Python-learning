# SUPER FUNCTION
# -Function used in a child class to call methods from a parent class (superclass). 
# -Allows you to extend the functionality of the inherited methods.  
# - In short we use the super function to reuse the constractor of a parent class. 
# NB: super() lets a child say: "parent, do your part first, then I will add mine"
# - Within the child class, you could use the super function with the constractor to assign any attributes that all of its siblings have in common such as color in the example below
# When used within any other method such as describe () in the example below, you can extend the functionality of that method

#Example:
# The big picture in the example below: 
# -The three shapes all need "color" and "filled"
# Without super(), we would wrie those two lines three times.
# With super(), we write them once, in "Shape", and each child says "parent, you do that part"
# super() means "my parent"
# super().something() means, "parent, please run my "something"
# USE 1: 
# -> super().__init__() shares the set-up. 
#   ->reuse the parent's set-up
#   ->The parent saves the the details all children share (color, filled).
#   ->The child saves only its own extra details (radius).
#   ->Without super(), we would repeat color and filled in every child.
#   ->In Class Circle below: 
#       ->when we write Circle("Red", "True", 5), Circle's __init__ runs and receives all three details; 
#       ->super().__init__(color, filled) hands the first two to Shape, which saves them. 
#       ->Then Circle saves (radius) itself. 
#       ->That's why print(circle.color) works event though Circle never wrote self.color
# USE 2:
# -> super().method() 
#   -> extend a parent's method
#   -> Method overiding = the child has a method with the same name as the parent, so the child's version is used instead of the parent's. 
#   ->calling super().describe() inside it runs the parent's version too, 
#   -> so we get both the child's message and the parent's message. 
#   -> In the example below, both Shape and Circle have a method called describe(). 
#   -> This is called method overriding: when a child has a method with the same name as its parent, the child's version wins.
# In class Circle below:
#   def describe(self):
       #print(f"It is a circle with an area of {3.14*self.radius*self.radius}") -> This is Circle's own message
       #super().describe() -> This also runs the parent's message ("It is Red and filled")

    #->So you get both: Circle's part first, then the parent's part. Without the super().describe() line, you'd get only Circle's message. That's      what  extending means: add to the parent's version instead of replacing it. 




class Shape:
    def __init__(self, color, filled):
        self.color = color
        self.filled = filled
    
    def describe(self): #extend functionality
        print(f"It is {self.color} and {'filled' if self.filled else 'not filled'}")

class Circle(Shape):
    def __init__(self, color, filled, radius):
        super().__init__(color, filled) #(color, filled) is the same for every shape, so the parent fills it in
        self.radius = radius #(radius) is only for circles, so the Circle fills it in
    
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


circle = Circle("Red", True, 5)
square = Square("Blue", False, 6)
triangle = Triangle("White", True, 4, 5)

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