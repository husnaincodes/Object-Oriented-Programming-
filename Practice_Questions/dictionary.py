class  Employee:
    def __init__(self):
        self.employees = {
             101: {
                "name": "Husnain",
                "age": 19,
                "salary": 80000
            },
            102: {
                "name": "Ali",
                "age": 25,
                "salary": 95000
            },
            103: {
                "name": "Ahmed",
                "age": 30,
                "salary": 120000
            }
        }
    def display_employee(self, employee_id):

        if employee_id in self.employees:
            employee = self.employees[employee_id]

            print("Name:", employee["name"])
            print("Age:", employee["age"])
            print("Salary:", employee["salary"])

        else:
            print("Employee ID not found")


e1 = Employee()

employee_id = int(input("Enter Employee ID: "))

e1.display_employee(employee_id)