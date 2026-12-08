# A School has teachers. The Teacher class sits inside School because teachers only matter as part of a school. The school makes its own teachers and keeps them in a list

class School:
    class Teacher: # the nested class. Saves name and subject
        def __init__(self, name, subject):
            self.name = name
            self.subject = subject
        
        def get_details(self): #Gives back one sentence about the teacher like (Humphrey, Python) but doesn't print it. 
            return f"{self.name}, {self.subject}"
    
    def __init__(self, school_name): # the school setup. The school saves its name and starts an empty list for teachers. 
        self.school_name = school_name
        self.teachers = []
    
    def add_teacher(self, name, subject): # hiring a teacher. 
        new_teacher = self.Teacher(name, subject) # means use my Teacher blueprint to make a new teacher. 
        self.teachers.append(new_teacher) #put that teacher in the staff list 
    
    def list_teachers(self):
        return[teacher.get_details() for teacher in self.teachers] #list comprehension; for each teacher in my staff list, ask for their details an collect all the answers in a new list. Then give that list back. 

school1 = School("Python Academy")
school2 = School("OOP Academy")

school1.add_teacher("Humphrey", "Python")
school1.add_teacher("Baraa", "Data Engineering")

school2.add_teacher("Jones", "OOP")
school2.add_teacher("Miles", "Go")

for teacher in school1.list_teachers():
    print(teacher)

for teacher in school2.list_teachers():
    print(teacher)