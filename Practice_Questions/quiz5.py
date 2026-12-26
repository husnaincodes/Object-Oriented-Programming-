
class Employee:
    def __init__(self, employee_name, attendance_percentage, task_completion_percentage):
        self.employee_name = employee_name
        self.attendance_percentage = attendance_percentage
        self.task_completion_percentage = task_completion_percentage


class Manager:
    def __init__(self, manager_name):
        self.manager_name = manager_name

    def calculate_performance(self, employee):
        attendance = employee.attendance_percentage * 0.40
        task_completion = employee.task_completion_percentage * 0.60

        performance_score = attendance + task_completion

        if performance_score >= 80:
            bonus = 2000
        else:
            bonus = 0

        total_reward = bonus

        print("Employee Name:", employee.employee_name)
        print("Performance Score:", performance_score)
        print("Bonus: Rs.", bonus)
        print("Total Reward: Rs.", total_reward)


# Creating objects
manager1 = Manager("Sarah")

employee1 = Employee("John", 90, 85)

# Calling method
manager1.calculate_performance(employee1)
