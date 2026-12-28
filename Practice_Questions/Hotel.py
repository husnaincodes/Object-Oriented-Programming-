
class RoomDetail:

    def __init__(self, room_type, rate_per_night, number_of_nights):
        self.room_type = room_type
        self.rate_per_night = rate_per_night
        self.number_of_nights = number_of_nights


class HotelReservation:

    def __init__(self):

       
        r1 = RoomDetail("Deluxe", 5000, 3)
        r2 = RoomDetail("Standard", 3000, 2)

        self.rooms = [r1, r2]

    def calculate_room_cost(self):
        total = 0

        for room in self.rooms:
            cost = room.rate_per_night * room.number_of_nights

            print("Room:", room.room_type)
            print("Room Cost:", cost)

            total = total + cost

        return total

    def display_bill(self):
        total = self.calculate_room_cost()

        if total > 20000:
            service_charge = total * 0.05
        else:
            service_charge = 0

        final_amount = total + service_charge

        print("Total Room Cost:", total)
        print("Service Charge:", service_charge)
        print("Final Amount:", final_amount)


h1 = HotelReservation()

h1.display_bill()
