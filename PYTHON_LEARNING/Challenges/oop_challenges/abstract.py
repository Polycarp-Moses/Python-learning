from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

# make Rectangle(Shape). It takes width and height in its __innit__, and area() returns width * height
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height
        

rectangle = Rectangle(5, 4)

print(rectangle.area())

#make square(Shape). It takes side, and area() returns side*side
class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side*self.side

square = Square(2)
print(square.area())


        

        