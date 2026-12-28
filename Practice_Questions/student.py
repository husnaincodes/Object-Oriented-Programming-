class CourseStudent:
    def __init__(self,student_name,assignment_mark,quiz_mark,exam_mark):
        self.student_name = student_name
        self.assignment_mark = assignment_mark
        self.quiz_mark = quiz_mark
        self.exam_mark = exam_mark
    def calculate_mark(self):

        final_mark  = self.assignment_mark+self.quiz_mark+self.exam_mark
        return final_mark
    
    def calculate_persentage(self):
        total_marks = 100
        percentage = (self.calculate_mark()/total_marks)*100
        return percentage
    
    def calculate_grade(self):
        percentage = self.calculate_persentage()
        if percentage >= 90:
            return "A"
        elif percentage >= 80:
            return "B"
        elif percentage >= 70:
            return "C"
        elif percentage >= 60:
            return "D"
        else:
            return "F"
    def print_student_info(self):
        print(f"{self.student_name}'s final mark is: {self.calculate_mark()} and percentage is: {self.calculate_persentage()} and grade is: {self.calculate_grade()}")

course_student1 = CourseStudent("John", 25, 20, 45)
course_student2 = CourseStudent("Alice", 30, 25, 40)

course_student1.calculate_mark()
course_student2.calculate_mark()
print(f"{course_student1.student_name}'s final mark is: {course_student1.calculate_mark()}")
print(f"{course_student2.student_name}'s final mark is: {course_student2.calculate_mark()}")

course_student1.calculate_persentage()
course_student2.calculate_persentage()

course_student1.calculate_grade()
course_student2.calculate_grade()

course_student1.print_student_info()
course_student2.print_student_info()



class CourseStudent:

    def __init__(self, student_name, quiz_marks, assignment_marks, final_test_marks):
        self.student_name = student_name
        self.quiz_marks = quiz_marks
        self.assignment_marks = assignment_marks
        self.final_test_marks = final_test_marks

    def calculate_total(self):
        return self.quiz_marks + self.assignment_marks + self.final_test_marks

    def calculate_percentage(self):
        return (self.calculate_total() / 300) * 100

    def check_result(self):
        if self.calculate_percentage() >= 50:
            return "Pass"
        else:
            return "Fail"


# Creating two objects
student1 = CourseStudent("Ali", 80, 70, 90)
student2 = CourseStudent("Ahmed", 40, 50, 30)

# Displaying results
print("Student:", student1.student_name)
print("Total:", student1.calculate_total())
print("Percentage:", student1.calculate_percentage())
print("Result:", student1.check_result())

print("-------------------")

print("Student:", student2.student_name)
print("Total:", student2.calculate_total())
print("Percentage:", student2.calculate_percentage())
print("Result:", student2.check_result())
