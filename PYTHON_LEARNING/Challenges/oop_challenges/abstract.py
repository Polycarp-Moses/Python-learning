from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height
        

rectangle = Rectangle(5, 4)

print(rectangle.area())

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side*self.side

square = Square(2)
print(square.area())


        

        