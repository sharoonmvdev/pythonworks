"""
10. Electricity Bill Calculator
    Create a function to calculate electricity bill using slab system.


"""
def electricity_bill(units):

    if units <= 100:

        bill = units * 2

    elif units <= 200:

        bill = (100 * 2) + (units - 100)* 3

    else:

        bill = (100*2) + (100*3) + (units - 200)* 4

    return bill

units = int(input("Enter the units consumed:"))

print("Electricity bill:",electricity_bill(units))



 