class EletricityBill:
    def __init__(self, customer_name, units_consumed):
        self.customer_name = customer_name
        self.units_consumed = units_consumed

    def calculate_bill(self):
        if self.units_consumed <= 100:
            return self.units_consumed * 10
        elif self.units_consumed <= 200:
            return 100 * 10 + (self.units_consumed - 100) * 15
        else:
            return 100 * 10 + 100 * 15 + (self.units_consumed - 200) * 20


bill1 = EletricityBill("Husnain", 800)
print(f"Electricity bill: {bill1.calculate_bill()}")

