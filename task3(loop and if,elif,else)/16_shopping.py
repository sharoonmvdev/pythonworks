"""
8. Write a program to check shopping delivery:
   Order amount > 2000 → Free delivery
   1000–2000 → Rs.50 delivery
   <1000 → Rs.100 delivery

"""

order_amt = 500

delivery = 0

if order_amt > 2000:

    delivery = 0

elif order_amt>=1000 and order_amt<=2000:

    delivery = 50

else:

    delivery = 100

print("Delivery cost:",delivery)

print("Total amount to be paid:",delivery+order_amt)


