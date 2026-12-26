class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
    def __add__(self, other):
        total_price = self.price + other.price
        total_quantity = self.quantity + other.quantity
        return Product("Total", total_price, total_quantity)

    def __sub__(self, other):
        price_difference = self.price - other.price
        quantity_difference = self.quantity - other.quantity
        return Product("Difference", price_difference, quantity_difference)

    def __mul__(self, other):
        total_quantity1 = self.price * self.quantity
        total_quantity2 = other.price * other.quantity
        return Product("Total", total_quantity1, total_quantity2)

    def __truediv__(self, other):
        price_ratio = self.price / other.price
        quantity_ratio = self.quantity / other.quantity
        return Product("Ratio", price_ratio, quantity_ratio)
    def __lt__(self, other):
        return self.price < other.price
    def __gt__(self, other):
        return self.price > other.price
    
product1 = Product("Product A", 100, 5)
product2 = Product("Product B", 150, 3)
added_product = product1 + product2
print("Added Product:")
print("Name:", added_product.name)
print("Price:", added_product.price)    
print("Quantity:", added_product.quantity)