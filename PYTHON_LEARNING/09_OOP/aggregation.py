# AGGREGATION
# - Represents a relationship where one object(the whole) contains references to one or more INDEPENDENT objects (the parts)
# - One object acts as a container(the whole), which can contain other objects (the parts). 

# IN SIMPLE TERMS:
# - One object holds other objects inside it, but those objects can exist on their own. 
# Think of a library and its books. A library holds many books. But if the library closes, the books still exist. They can go to another library or to someone's home. The books don't depend on the library. 
# "Has-a" versus "is-a" - this is the difference from iheritance and it helps to remember it:

#   - Inheritance is "is-a": a Dog is an Animal.
#   - Aggregation is "has-a": a library has books

#With inheritance, the child gets its parent's code. With aggregation, one object simply stores other objects in a variable, usually a list. 

#Example 1:

class Library: #the whole
    def __init__(self, name):
        self.name = name

        # to achieve aggregation, create an attribute of books within the Library constructor as below. This will be an empty list

        self.books = [] 

    # then add your books (book1, book2, book3) to the list of books created above

    def add_book(self, book): 
        self.books.append(book)
    
    def list_books(self):
        return [f"{book.title} by {book.author}"for book in self.books]

class Book: #the independent objects
    def __init__(self, title, author):
        self.title = title
        self.author = author

library = Library("New york Public Library")

# The book objects below exist independent of the Library object above

book1 = Book("Harry Potter", "J.K. Rowling")
book2 = Book("The Hobbit", "J.R.R. Tolkein")
book3 = Book("The River Between", "Ngugi Wathiong'o")

library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

print(library.name)

for book in library.list_books():
    print(book)

#Example 2:

# class Book:
#     def __init__(self, title):
#         self.title = title

# class Library:
#     def __init__(self, name):
#         self.books = []
    
#     def add_book(self, book):
#         self.books.append(book)

# book1 = Book("Python Basics")
# book2 = Book("Learn OOP")

# library = Library("city Library")
# library.add_book(book1)
# library.add_book(book2)

# for book in library.books:
#     print(book.title)

# What to notice:
#   - self.books = [] is a list inside the Library, which will hold Book objects.
#   - The books are created outside the library, before it exists. That's what "independent" means.
#   - add_book(book1) doesn't copy the book. It stores a reference to the same book.
#   - If you delete library, book1 and book2 still exist. 