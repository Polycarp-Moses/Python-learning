# @property 
# - Decorator used to define a method as a property (it can be accessed like an attribute).
# Benefit: Add additional logic when read, write, or delete attributes.
# Gives you getter, setter, and deleter method. 

# IN SIMPLE TERMS:
# A property is a method that you use like a plain attribute (no brackets): rectangle.width
# You write rectangle.width, with no brackets, but behind the scenes Python runs a method. 
# This lets you add rules when someone reads, changes or deletes a value. 
# Think of a bank teller window. You don't reach into the safe yourself. You talk to the teller, who checks the rules (is there enough money? is the amount valid?) and then handles the safe. The teller is the property and the safe is the _width. 
# The real value is stored with an underscore: self._width. 
# A leading underscore (_width) means "private": it is for use INSIDE the class only. 
# The property(no underscore) is the guard around it.
#  
# 1. GETTER @property
        # - Use it to read the value, or format it (e.g add "cm")

# 2. SETTER @width.setter
        # - use it to check the value before saving it. 
# 3. DELETER @width.deleter
        # - Use it to remove the value and run any extra logic. 

class Rectangle:
    def __init__(self, width, height):
        self._width = width
        self._height = height
    
    # Getter(reading). It runs when we write rectangle.width. It reads the stored _width and adds formatring(one decimal place plus cm). Why the underscore?, - because _width is the real stored value, and width(without underscore) is the property that guards it.  
    @property
    def width(self):
        return f"{self._width:.1f}cm"
    
    @property
    def height(self):
        return f"{self._height:.1f}cm"
    
    # Setter(changing). Take one of the attributes and creata a setter method. It runs when we write rectangle.width = 5. It checks the rule first. A good value is stored and a bad value like -4 is refused with a message. Inside it, write self._width, (not self.width), otherwise it calls itself forever(RecursionError) 
    @width.setter 
    def width(self, new_width):
        if new_width > 0:
            self._width = new_width
        else:
            print("Width must be greater than zero")
    
    @height.setter
    def height(self, new_height):
        if new_height > 0:
            self._height = new_height
        else:
            print("Height must be greater than zero")

    # Deleter(deleting). It runs when we write del rectangle.width. It removes the stored value and prints the message.
    @width.deleter
    def width(self):
        del self._width
        print("Width has been deleted")
    
    @height.deleter
    def height(self):
        del self._height
        print("Height has been deleted")

rectangle = Rectangle(3, 4)

rectangle.width = 5 #This runs the setter by writing. 
rectangle.height = -4 #This runs the setter by writing. 

#del rectangle.width # runs the deleter
#del rectangle.height

print(rectangle.width) # READING. This runs the getter and prints. 
print(rectangle.height)