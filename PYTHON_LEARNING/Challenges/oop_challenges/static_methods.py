class Temperature:

    @staticmethod
    def celsius_to_fahrenheit(c):
        return c * 9 / 5 + 32
    
    @staticmethod
    def is_freezing(c):
        if c <= 0:
            return True 
        else:
            return False
    
print(Temperature.celsius_to_fahrenheit(100))
print(Temperature.is_freezing(78))