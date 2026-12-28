
class Employee:

    def __init__(self, employee_name, monthly_salary):
        self.employee_name = employee_name
        self.monthly_salary = monthly_salary


class Company:

    def __init__(self, company_name, employees):
        self.company_name = company_name
        self.employees = employees

    def display_employees(self):
        print("Company:", self.company_name)

        for employee in self.employees:
            print("Name:", employee.employee_name)
            print("Salary:", employee.monthly_salary)

    def calculate_payroll(self):
        total = 0

        for employee in self.employees:
            total = total + employee.monthly_salary

        return total


e1 = Employee("Ali", 30000)
e2 = Employee("Ahmed", 40000)
e3 = Employee("Hassan", 50000)

employee_list = [e1, e2, e3]


c1 = Company("ABC Company", employee_list)

c1.display_employees()

print("Total Payroll:", c1.calculate_payroll())
