"""
10. Shopping Cart Total
    User enters item prices continuously. Stop when user types "done". Calculate total bill.

"""

total = 0

while(True):

    price = input("Enter the item price(type 'done' to stop):")

    if price == "done":

        break

    total += float(price)

print("Total bill:",total)






