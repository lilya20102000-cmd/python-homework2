class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def calculate_total_price(self):
        return self.price * self.quantity

    def display_info(self):
        print("Товар:", self.name)
        print("Ціна:", self.price)
        print("Кількість:", self.quantity)


product = Product("Хліб", 20, 3)
product.display_info()
print("Загальна вартість:", product.calculate_total_price())
