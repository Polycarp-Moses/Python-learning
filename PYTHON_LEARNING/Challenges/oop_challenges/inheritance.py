class Vehicle:
    def __init__(self, brand):
        self.brand = brand
    
    def start(self):
        print(f"{self.brand} is starting")
    
#vehicle = Vehicle("Toyota")
#vehicle.start()

class Car(Vehicle):
    def honk(self):
        print("Beep!")

class Bike(Vehicle):
    def ring(self):
        print("Ring ring!")

car = Car("Toyota")
bike = Bike("Phoenix")

car.start()
car.honk()

bike.start()
bike.ring()