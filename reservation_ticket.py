import uuid


class ReservationTicket:
    def __init__(self, user, hotel, check_in, check_out):
        self.user = user
        self.hotel = hotel
        self.check_in = check_in
        self.check_out = check_out
        self.nights = (check_out - check_in).days
        self.total_price = self.nights * hotel.price_per_night
        self.confirmation_number = str(uuid.uuid4())[:8].upper()

    def __str__(self):
        return (
            f"\n--- Reservation Confirmation ---\n"
            f"Confirmation #: {self.confirmation_number}\n"
            f"Guest: {self.user.name} ({self.user.email})\n"
            f"Hotel: {self.hotel.name} — {self.hotel.location}\n"
            f"Check-in: {self.check_in}\n"
            f"Check-out: {self.check_out}\n"
            f"Nights: {self.nights}\n"
            f"Total: ${self.total_price}\n"
            f"--------------------------------"
        )
