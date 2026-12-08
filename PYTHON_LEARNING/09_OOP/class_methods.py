# CLASS METHODS
# Class method = allows operations related to the class itself. 
# Take (cls) as the first parameter, which represents the class itself, whereas instance methods take self (self). 
# Self in instance methods refers to any object created from that class while cls in class methods refers to the class itself, not any object.  

# instance methods = best for operations on instances of the class (objects)
# static methods = best for utility functions that do not need access to class data
# class methods = best for class-level data or require access to the class itself, such as when we are working with class variables. 
# How to choose:
    #Ask what the method needs:
        # One objects data, so use a normal method with self. (instance method)
        # The class's shared data, so use a class with method cls. 
        # Neither, so use a static method. 

class Student:

    count = 0 #class variable to count how many students we create.
    total_gpa = 0 #class variable to hold total gpa

    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa
        Student.count  += 1 #whenever we create a Student object, increase count by one. 
        Student.total_gpa += gpa
    
    #instance method
    def get_info(self): 
        return f"{self.name} = {self.gpa}"
    
    #class method
    @classmethod
    def get_count(cls):
        return f"Total number of students: {cls.count}"
    
    #class method to get average gpa
    @classmethod
    def get_average_gpa(cls):
      if cls.count == 0:
          return "Average gpa: 0.00"
      else:
          return f"Average gpa: {cls.total_gpa / cls.count:.2f}"  

student1 = Student("Kamau", 4.0)
student2 = Student("Willy", 3)
student3 = Student("Jack", 3.3)


# call the class method - start with the name of the class followed by the cass method 

print(Student.get_count())
print(Student.get_average_gpa())