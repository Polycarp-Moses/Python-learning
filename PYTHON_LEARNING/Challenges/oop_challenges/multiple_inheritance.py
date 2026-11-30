class Animal:
    def __init__(self, name):
        self.name = name
        
class Prey(Animal):
    def eaten(self):
        print(f"{self.name} was eaten")

class Predator(Animal):
    def eat(self):
        print(f"{self.name} has eaten")

class Frog(Prey, Predator):
    def jump(self):
        print(f"{self.name} has jumped")

frog = Frog("Kermit")


frog.eaten()
frog.eat()
frog.jump()