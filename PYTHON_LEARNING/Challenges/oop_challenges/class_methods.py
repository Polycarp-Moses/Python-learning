class Product:
    total_items = 0
    total_value = 0

    def __init__(self, name, price):
        self.name = name
        self.price = price
        Product.total_items += 1
        Product.total_value += price
    
    def describe(self):
        return f"{self.name} costs {self.price}"
    
    @classmethod
    def get_total_value(cls):
        return f"Total value of all products: {cls.total_value}"
    
    @classmethod
    def get_average_price(cls):
        if cls.total_items == 0:
            return "Average price is: 0.00"
        else:
            return f"Average price is: {cls.total_value / cls.total_items:.2f}"

product1 = Product("Lenovo Laptop", 150)
product2 = Product("Iphone", 100)
product3 = Product("Samsung Phone", 100)

print(Product.get_total_value())
print(Product.get_average_price())

print(product1.describe())
print(product2.describe())
print(product3.describe())