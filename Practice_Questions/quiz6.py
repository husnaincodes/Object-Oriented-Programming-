class Book:
    
    def __init__(self, title,price):
        self.title = title
        self.price = price
    def __add__(self, other):
        total_price = self.price + other.price
        return total_price
    
book1 = Book("Python Programming", 1500)
book2 = Book("Data Science", 2000)

total = book1 + book2

print("Total Price:", total)