"""
12. Shopping Cart Total
    Create a function that accepts item prices and returns total bill amount

"""

def total_bill(n):

    total = 0

    for i in range(n):

        price = float(input("Enter iteam price:"))

        total += price

    return total

n = int(input("Enter the no of items:"))

print("Total bill amount:",total_bill(n))


    