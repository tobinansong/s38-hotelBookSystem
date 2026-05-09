# Hotel Booking System

A console-based Python application for browsing and booking hotels.

## Features

- View a list of available hotels with pricing and room availability
- Book a hotel room by selecting dates (must be 18+)
- View all your reservations with confirmation details

## Classes

| Class | Description |
|-------|-------------|
| `Hotel` | Represents a hotel with name, location, rooms, and pricing |
| `User` | Represents a guest who can book hotels and view reservations |
| `ReservationTicket` | Stores booking details including confirmation number and total price |

## Usage

```bash
python main.py
```

You'll be prompted for your name, age, and email, then presented with a menu:

```
1. Show available hotels
2. Book a hotel
3. View my reservations
4. Exit
```

## Requirements

- Python 3.x
