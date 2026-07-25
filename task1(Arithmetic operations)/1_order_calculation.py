"""
E-commerce Order Calculation

An online store has the following pricing:

* Item price = ₹750
* Quantity = 4
* Discount = 10% on total price
* Delivery charge = ₹50 (only if the total after discount is less than ₹2000)

Task: Calculate the final amount to be paid.

"""

item_price = 750

qty = 4

total_price = item_price * qty

discount_amount = (10/100) * total_price

#price after discount
final_price = total_price - discount_amount

delivery_cost = 50

if final_price < 2000:

    print("Final price:",final_price + delivery_cost)

else:

    print("Final price:",final_price)





