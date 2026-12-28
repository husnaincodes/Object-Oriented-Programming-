
class Ticket:

    def __init__(self, ticket_type, ticket_price, number_of_tickets):
        self.ticket_type = ticket_type
        self.ticket_price = ticket_price
        self.number_of_tickets = number_of_tickets


class EventBooking:

    def __init__(self, tickets):
        self.tickets = tickets

    def calculate_subtotal(self):
        total = 0

        for ticket in self.tickets:
            total = total + (ticket.ticket_price * ticket.number_of_tickets)

        return total

    def calculate_discount(self):
        if self.calculate_subtotal() >= 15000:
            return self.calculate_subtotal() * 0.10
        else:
            return 0

    def display_bill(self):
        print("Subtotal:", self.calculate_subtotal())
        print("Discount:", self.calculate_discount())

        final_amount = self.calculate_subtotal() - self.calculate_discount()

        print("Final Payable Amount:", final_amount)


# Creating tickets independently
t1 = Ticket("VIP", 5000, 2)
t2 = Ticket("Standard", 2000, 3)

# Creating booking
ticket_list = [t1, t2]

booking = EventBooking(ticket_list)

booking.display_bill()
