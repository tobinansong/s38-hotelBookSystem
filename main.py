from datetime import datetime
from hotel import Hotel
from user import User


def show_hotels(hotels):
    print("\n=== Available Hotels ===")
    for i, hotel in enumerate(hotels, 1):
        print(f"  {i}. {hotel}")
    print()


def book_hotel(user, hotels):
    show_hotels(hotels)
    try:
        choice = int(input("Select a hotel (number): ")) - 1
        if choice < 0 or choice >= len(hotels):
            print("Invalid selection.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    hotel = hotels[choice]

    try:
        check_in = datetime.strptime(
            input("Check-in date (YYYY-MM-DD): "), "%Y-%m-%d"
        ).date()
        check_out = datetime.strptime(
            input("Check-out date (YYYY-MM-DD): "), "%Y-%m-%d"
        ).date()
    except ValueError:
        print("Invalid date format.")
        return

    if check_out <= check_in:
        print("Check-out must be after check-in.")
        return

    ticket = user.book_hotel(hotel, check_in, check_out)
    if ticket:
        print(ticket)
    else:
        print("Sorry, no rooms available at that hotel.")


def view_reservations(user):
    reservations = user.get_reservations()
    if not reservations:
        print("\nYou have no reservations.")
        return
    for ticket in reservations:
        print(ticket)


def main():
    hotels = [
        Hotel("The Grand Palace", "New York", 5, 250),
        Hotel("Ocean Breeze Resort", "Miami", 3, 180),
        Hotel("Mountain View Lodge", "Denver", 7, 120),
        Hotel("City Center Inn", "Chicago", 4, 150),
    ]

    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    user = User(name, input("Enter your email: "), age)
    print(f"\nWelcome, {user.name}!")

    while True:
        print("\n--- Hotel Booking System ---")
        print("1. Show available hotels")
        print("2. Book a hotel")
        print("3. View my reservations")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            show_hotels(hotels)
        elif choice == "2":
            book_hotel(user, hotels)
        elif choice == "3":
            view_reservations(user)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
