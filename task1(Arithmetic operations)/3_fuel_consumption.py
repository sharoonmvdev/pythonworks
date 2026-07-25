"""
Fuel Consumption
A bike travels 180 km using 6 liters of petrol. Petrol price is ₹110 per liter.

Task: Find:

* Mileage (km per liter)
* Total cost of petrol used
* Cost per km

"""

total_km = 180

total_petrol_in_ltr  = 6

petrol_price_per_ltr = 110

print("Mileage:",total_km / total_petrol_in_ltr,"km/l")

total_price = total_petrol_in_ltr * petrol_price_per_ltr

print("Total cost of petrol used:",total_price)

cost_per_km = total_price / total_km

print("Cost per km:",cost_per_km)



