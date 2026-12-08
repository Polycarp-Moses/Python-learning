# MAGIC METHODS
# They are also known as Dunder methods (meaning 'double underscore'): __init__, __str__, __eq__
# They are automatically called by many python's built- in operations.
# They allow developers to define or customize the behavior of objects. 

# Examples:
class Student:

    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa
    
    def __str__(self):
        return f"name: {self.name} gpa: {self.gpa}"
    
    def __eq__(self, other):
        return self.gpa == other.gpa
    
    def __gt__(self, other):
        return self.gpa > other.gpa


# Demonstration

class Book:

    def __init__(self, title, author, num_pages):
        self.title = title
        self.author = author
        self.num_pages = num_pages
    
    # returning a string representation of the object
    def __str__(self): 
        return f"'{self.title}' by {self.author}"
    
    # examining two objects for equality
    def __eq__(self, other):
        return self.title == other.title and self.author == other.author
    
    # less than
    def __lt__(self, other):
        return self.num_pages < other.num_pages
    
    # greater than
    def __lt__(self, other):
        return self.num_pages > other.num_pages
    
    # Add
    def __add__(self, other):
        return self.num_pages + other.num_pages
    
    # search for a keyword in an object
    def __contains__(self, keyword):
        return keyword in self.title or keyword in self.author
    
    # search for a key using indexes given an object 
    def __getitem__(self, key):
        if key == "title":
            return self.title
        elif key == "author":
            return self.author
        elif key == "num_pages":
            return self.num_pages

book1 = Book("The Hobbit", "J.R.R. Tokien", 310)
book2 = Book("The River Between", "Ngugi Wathiong'o", 250)
book3 = Book("The Concubine", "Njeri Ngugi", 200)
book4 = Book("The Hobbit", "J.R.R. Tokien", 290)

print(book1) 
print(book2) 
print(book3) 
print(book1 == book4)
print(book1 < book2)
print(book4 > book2)
print(book1 + book2)
print("River" in book2)
print(book1['title'])
print(book4['author'])
print(book3['num_pages'])