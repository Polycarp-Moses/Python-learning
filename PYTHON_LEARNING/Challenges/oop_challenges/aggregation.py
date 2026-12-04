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

student1 = Student("Moses", 95)
student2 = Student("Kamau", 90)
student3 = Student("Njeri", 40)

classroom = Classroom("Form 4 West")
classroom.add_students(student1)
classroom.add_students(student2)
classroom.add_students(student3)

classroom.show_students()
