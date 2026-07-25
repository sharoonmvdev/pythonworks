"""
 E-Commerce Cart System
    - Add products until the user stops.
    - Calculate final bill amount.

"""

total = 0

while True:

    product = input("Enter product name (or 'stop' to finish): ")

    if product.lower() == "stop":

        break

    price = float(input("Enter product price: "))

    total += price

print("Final Bill Amount:", total)