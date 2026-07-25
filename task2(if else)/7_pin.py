"""
7. Store a correct PIN 1234.
   Ask the user to enter PIN.
   Display "Access granted" or "Wrong PIN".

"""

db_pin = 1234

pin = int(input("Enter a PIN:"))

if db_pin == pin:

    print("Access granted")

else:

    print("Wrong PIN")

