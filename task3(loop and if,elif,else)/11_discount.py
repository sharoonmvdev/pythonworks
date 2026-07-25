"""
3. Write a program to calculate discount:
   Purchase amount:
   <1000 → 5%
   1000–5000 → 10%
   >5000 → 15%

"""

discount = 0

purchase_amt = int(input("Enter the purchase amount:"))

if purchase_amt < 1000:

    discount = purchase_amt * 5/100

elif purchase_amt <= 5000:

    discount = purchase_amt * 10/100

else:

    discount = purchase_amt * 15/100

print("Discount Price:",purchase_amt - discount)

