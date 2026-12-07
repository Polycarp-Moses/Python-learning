# AGGREGATION CHALLENGE

class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

class Classroom:
    def __init__(self, name):
        self.name = name
        self.students = []

    def add_students(self, student):
        self.students.append(student)
    
    def show_students(self):
        for student in self.students:
            print(f"{student.name} scored {student.grade}")
    
    def average(self):
        # 1. Make an empty list for the grades
        grades = []
        # 2. go through each student and add their grade to the list 
        for student in self.students:
            grades.append(student.grade)
        # 3. return the sum of the grades divided by how many they are
        return sum(grades)/len(grades)

student1 = Student("Moses", 95)
student2 = Student("Kamau", 90)
student3 = Student("Njeri", 40)

classroom = Classroom("Form 4 West")
classroom.add_students(student1)
classroom.add_students(student2)
classroom.add_students(student3)

classroom.show_students()

print(classroom.average())