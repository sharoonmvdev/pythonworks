"""
 Food Delivery Ordering System
    - Display menu items.
    - Allow multiple orders and generate bill.

"""
total = 0

print("MENU:")
print("1. Burger - rs.100 ")
print("2. Pizza  - rs.200")
print("3. Sandwich - rs.80")

while True:
    choice = input("Enter item number (or 'done' to finish): ")

    if choice.lower() == "done":

        break

    if choice == "1":

        total += 100

    elif choice == "2":

        total += 200

    elif choice == "3":

        total += 80
    else:
        print("Invalid Choice")

print("Total Bill Amount:", total)

