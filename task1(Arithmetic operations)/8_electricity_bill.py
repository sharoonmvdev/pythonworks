"""
Electricity Bill Calculation*
Electricity usage:

* First 100 units → ₹5/unit
* Next 100 units → ₹7/unit
* Remaining units → ₹10/unit

User consumed 250 units.

Task: Calculate total bill.

""" 

units = 250

bill = 0

if units <= 100:

    bill = units * 5

elif units <= 200:

    bill = (100 * 5) + ((units - 100) * 7)

else:

    bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)

print("Total Electricity Bill :", bill) 