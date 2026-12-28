class Student:
    def __init__(self, name, assigment_mark, quiz_mark,exam_mark):
        self.name = name
        self.assigment_mark = assigment_mark
        self.quiz_mark = quiz_mark
        self.exam_mark = exam_mark
    def calculate_final_mark(self):
        final_mark = (self.assigment_mark * 0.3) + (self.quiz_mark * 0.2) + (self.exam_mark * 0.5)
        return final_mark  
     
        if final_mark >= 90:
            return "A"
        elif final_mark >= 80:
            return "B"
        elif final_mark >= 70:
            return "C"
        elif final_mark >= 60:
            return "D"
        else:
            return "F"
        print(f"{self.name}'s final mark is: {final_mark}")