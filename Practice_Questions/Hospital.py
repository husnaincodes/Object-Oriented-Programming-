class Patient:
    def __init__(self,patient_name,patient_age):
        self.name = patient_name
        self.age = patient_age

class Appointment :
    def __init__(self,doctor_name,doctor_fee):
        self.doctor_name = doctor_name
        self.doctor_fee = doctor_fee

    def display_appointment(self,a):
        print("Patient Name:", a.name)
        print("Patient Age:", a.age)
        print("Doctor Name:", self.doctor_name)
        print("Consultation Fee:", self.doctor_fee)


p1 = Patient("Ahmad",56)
d1 = Appointment("Ali Haider",2400)


d1.display_appointment(p1)