class Gaara:
    def __init__(self, name, id_card, salary):
        self.name = name
        self.id_card = id_card
        self.salary = salary
    def calculate_bonus(self):
        if self.salary > 50000:
            bonus = self.salary * 0.10
        else:
            bonus = 0
        return bonus
    def calculate_total_salary(self):
        total_salary = self.salary + self.calculate_bonus()
        return total_salary
Ale = Gaara("Ale", "12345", 60000)
Ahmed = Gaara("Ahmed", "67890", 40000)

print(f"{Ale.name}'s bonus is: {Ale.calculate_bonus()} and total salary is: {Ale.calculate_total_salary()}")
print(f"{Ahmed.name}'s bonus is: {Ahmed.calculate_bonus()} and total salary is: {Ahmed.calculate_total_salary()}")