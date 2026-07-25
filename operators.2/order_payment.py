"""
item_price = 950

quantity = 5

discount = 8% on total price

delivery_charge = 47

find final amount

"""

item_price = 950

delivery_charge = 47

qty = 5

total_price = item_price * qty

discount = 8

discount_amount = (8/100)*total_price

final_price = (total_price - discount_amount) + delivery_charge

print("final price:",final_price)

