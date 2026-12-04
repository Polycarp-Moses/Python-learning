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

#EXAMPLE 1:
# We have two kinds of things: a library and books: A Book knows its title and author. A Library knows its name, and it has a shelf(an empty list) where it can keep books. 
# The important point is the order:
#   1. The books are made first, on their own.
#   2. Then the library is told to put them on its shelf.
# The library doesn't create the books. It only holds them. That's why aggregation says the parts are independent. The books exist whether or not the library does. 


# (Part 1: Book, the independent parts) A blueprint for a book. When a book is made, it saves its title and author. That's all a book does, it knows nothing about libraries

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

# (Part 2: Library, the whole) A library is made with a name, which it saves. 

class Library:
    def __init__(self, name):
        self.name = name
        
        self.books = [] # This is the aggregation line. It creates an empty shelf(list) inside the library. Right now the shelf holds nothing.

    # An action: "give me a book and I will put it on my shelf". append adds the book to the end of the list. The book you pass in is a real Book object, not just text. 

    def add_book(self, book): 
        self.books.append(book)
    
    # An action: "go through my shelf and give me one sentence for each book". We achieve this through list comprehensions:

    def list_books(self):
        return [f"{book.title} by {book.author}"for book in self.books]

# (Part 3, Using them)
# Create the library. Its shelf (self.books) starts empty:

library = Library("New york Public Library")

# Create three books on their own. The library isn't involved yet. This is the independent part. 

book1 = Book("Harry Potter", "J.K. Rowling")
book2 = Book("The Hobbit", "J.R.R. Tolkein")
book3 = Book("The River Between", "Ngugi Wathiong'o")

# Now put each book on the library's shelf. The shelf goes from empty, to 1 book, to 2, to 3:

library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

# Print the library name:
print(library.name)

# list_books() gives back the list of sentences, and the loop prints each one on its own line:
for book in library.list_books():
    print(book)


#EXAMPLE 2:
# A football team has players, but the players exist on their own. They can leave and join another team. 

class Player: # the independent parts
    def __init__(self, name, position):
        self.name = name
        self.position = position

class Team: # the whole
    def __init__(self, name):
        self.name = name
        self.players = [] # the empty squad list(the aggregation)
    
    def add_players(self, player):
        self.players.append(player)
    
    def show_squad(self):
        for player in self.players:
            print(f"{player.name} plays as a {player.position}")

# Make the players on their own
player1 = Player("Kamau", "Striker")
player2 = Player("Saka", "Winger")

# Make the team and sign the players
team = Team("Nairobi FC")
team.add_players(player1)
team.add_players(player2)

team.show_squad()

# Prove they are independent (output shows Kamau still exists though the team has been deleted)
del team
print(player1.name)