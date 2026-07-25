"""
Train Ticket Reservation
    - Check seat availability before booking.
    - Update available seats after booking.

"""
seats = 100

print("Available Seats:", seats)

book = int(input("Enter number of seats to book: "))

if book <= seats:

    seats = seats - book

    print("Ticket Booked Successfully")

    print("Remaining Seats:", seats)

else:

    print("Seats Not Available")
