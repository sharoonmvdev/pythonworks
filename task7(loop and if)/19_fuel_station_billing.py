"""
 Fuel Station Billing
    - Enter fuel type and quantity.
    - Calculate total amount.

"""

choice = int(input("Enter the fuel type(if petrol enter 1, if diseal enter 2):"))

quantity = float(input("Enter the quantity of fuel consumed in litres:"))

if choice == 1:

    amount = quantity * 106

    print("Fuel Type: Petrol")

elif choice == 2:

    amount = quantity * 90

    print("Fuel Type: Diseal")

else:

    print("Invalid fuel type")

    exit()


print("Quantity:", quantity, "litres")

print("Total Amount:", amount)



