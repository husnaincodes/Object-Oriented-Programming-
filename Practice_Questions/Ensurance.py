
class VehicleInsurance:

    def __init__(self, vehicle_value, base_rate):
        self.vehicle_value = vehicle_value
        self.base_rate = base_rate

    def calculate_premium(self):
        return self.vehicle_value * self.base_rate


class CommercialVehicleInsurance(VehicleInsurance):

    def __init__(self, vehicle_value, base_rate, commercial_fee):

        super().__init__(vehicle_value, base_rate)

        self.commercial_fee = commercial_fee

    def calculate_premium(self):
        return super().calculate_premium() + self.commercial_fee


# Creating parent object
v1 = VehicleInsurance(1000000, 0.03)

# Creating child object
v2 = CommercialVehicleInsurance(1000000, 0.03, 5000)

print("Normal Insurance Premium:", v1.calculate_premium())

print("Commercial Insurance Premium:", v2.calculate_premium())
