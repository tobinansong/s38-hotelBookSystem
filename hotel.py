class Hotel:
    def __init__(self, name, location, available_rooms, price_per_night):
        self.name = name
        self.location = location
        self.available_rooms = available_rooms
        self.price_per_night = price_per_night

    def book_room(self):
        if self.available_rooms > 0:
            self.available_rooms -= 1
            return True
        return False

    def __str__(self):
        return (f"{self.name} | {self.location} | "
                f"${self.price_per_night}/night | "
                f"{self.available_rooms} rooms available")
