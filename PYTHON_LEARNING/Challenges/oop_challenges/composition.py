class Room:
    def __init__(self, name):
        self.name = name

class Person:
    def __init__(self, name):
        self.name = name

class Home:
    def __init__(self, address):
        self.address = address
        self.rooms = [Room("Bedroom"), Room("Kitchen"), Room("Bathroom")]
        self.residents = []
    
    def add_resident(self, person):
        self.residents.append(person)
    
    def describe(self):
        print(self.address)
        for room in self.rooms:
            print(room.name)
        for person in self.residents:
            print(person.name)

person1 = Person("Michael")
person2 = Person("Jane")

home = Home("12 Moi Avenue")
home.add_resident(person1)
home.add_resident(person2)

home.describe()