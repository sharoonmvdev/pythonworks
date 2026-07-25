"""
Inventory Management System
    - Track product stock.
    - Display low-stock warning when quantity is below 10.

"""

product = input("Enter product name: ")

stock = int(input("Enter stock quantity: "))


if stock < 10:

    print("Warning: Low Stock!")

else:
    
    print("Stock Level is Good")
