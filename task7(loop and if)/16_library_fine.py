"""
 Library Fine Calculator
    - Enter delayed return days.
    - Calculate fine amount.

"""

delayed_days = int(input("Enter the dalayed days:"))

if delayed_days >=80:

    fine = 100

elif delayed_days >=60:

    fine = 50

elif delayed_days>=30:

    fine =30

else:

    fine = 15

print("Fine:",fine)


