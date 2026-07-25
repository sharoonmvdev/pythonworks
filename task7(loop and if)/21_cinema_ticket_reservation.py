"""
Cinema Seat Booking System
    - Display available seats.
    - Prevent duplicate seat bookings.

"""
seats = 5

while True:

    print("Available Seats:", seats)

    seat = int(input("Enter seats to book (0 to stop): "))

    if seat == 0:

        break

    if seat <= seats:

        seats = seats - seat

        print("Booking Successful")

    else:
        print("Not enough seats available")

print("Booking Closed")
