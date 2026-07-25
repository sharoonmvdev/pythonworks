"""
Parking Fee Calculator
    - Enter parking duration.
    - Calculate parking fee.

"""

hours = int(input("Enter parking duration (in hours): "))

if hours <= 2:

    fee = hours * 10

else:

    fee = hours * 20

print("Parking Fee:", fee)