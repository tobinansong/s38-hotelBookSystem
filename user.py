from reservation_ticket import ReservationTicket


class User:
    def __init__(self, name, email, age):
        self.name = name
        self.email = email
        self.age = age
        self.reservations = []

    def book_hotel(self, hotel, check_in, check_out):
        if self.age < 18:
            print("You must be at least 18 years old to book a hotel.")
            return None

        if hotel.book_room():
            ticket = ReservationTicket(self, hotel, check_in, check_out)
            self.reservations.append(ticket)
            return ticket
        return None

    def get_reservations(self):
        return self.reservations
