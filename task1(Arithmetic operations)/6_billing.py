"""
Grocery Store Billing
A customer buys:

* Rice: 5 kg at ₹60/kg
* Sugar: 2 kg at ₹45/kg
* Oil: 1.5 liters at ₹150/liter

A discount of ₹100 is applied if the total exceeds ₹500.

Task: Calculate the final bill.


"""
rice_price = 60

rice_qty = 5

total_rice = rice_price *rice_qty

sugar_price = 45

sugar_qty = 2

total_sugar = sugar_price * sugar_qty

oil_price = 150

oil_qty = 1.5

total_oil =oil_price * oil_qty

total = total_rice + total_oil + total_sugar

discount = 100

if total > 500:

    print("Final amount:",total - discount)

else:

    print("Final amount:",total)