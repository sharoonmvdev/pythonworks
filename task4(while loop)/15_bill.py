"""
15. Electricity Bill Calculator
    Ask user for units consumed. Calculate bill until user enters 0. Apply simple slab rates (you can define logic).

"""

while True:

    units = int(input("Enter units consumed( 0 to stop ):"))

    if units == 0:
        break

    if units <= 100:

        bill = units * 5

    elif units <= 200:

        bill = units * 7

    else:

        bill = units * 10

    print("Electricity Bill:",bill)

print("Ends")
