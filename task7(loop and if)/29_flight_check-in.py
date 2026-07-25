"""
 Flight Check-In System
    - Verify ticket number.
    - Check baggage weight limits.

"""
ticket = input("Enter Ticket Number: ")

if ticket == "FL123":

    weight = float(input("Enter Baggage Weight (kg): "))

    if weight <= 20:

        print("Check-In Successful")

    else:

        print("Baggage Weight Exceeded Limit")

else:
    
    print("Invalid Ticket Number")