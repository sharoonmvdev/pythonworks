"""
6. Write a program to calculate taxi fare:
   First 5 km → Rs.10/km
   Next 5 km → Rs.8/km
   Remaining → Rs.5/km

"""

rs = 0

km = int(input("Enter the km:"))

if km<=5:

    rs = km * 10

elif km<=10:

    rs = 5 * 10  + (km - 5)* 8

else:

    rs = 5 * 10 + 5 * 8 + (km -10) * 5

print("Taxi fare:",rs)


