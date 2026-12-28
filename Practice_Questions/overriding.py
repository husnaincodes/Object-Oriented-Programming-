
class StaffMember:

    def __init__(self, name, annual_salary):
        self.name = name
        self.annual_salary = annual_salary

    def calculate_bonus(self):
        return self.annual_salary * 0.05


class PermanentEmployee(StaffMember):

    def calculate_bonus(self):
        return self.annual_salary * 0.10


class ContractEmployee(StaffMember):

    def calculate_bonus(self):
        return self.annual_salary * 0.06


# Creating objects
s1 = StaffMember("Ali", 500000)

s2 = PermanentEmployee("Ahmed", 600000)

s3 = ContractEmployee("Hassan", 400000)

# Storing objects in a list
staff_list = [s1, s2, s3]

# Using loop
for staff in staff_list:

    print("Employee:", staff.name)
    print("Bonus:", staff.calculate_bonus())
    print("-------------------")
