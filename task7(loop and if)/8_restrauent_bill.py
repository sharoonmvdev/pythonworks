"""
Restaurant Bill Generator
   - Allow users to order multiple items.
   - Calculate and display the total bill.

"""

total = 0

while True:
    item = input("Enter the item's amount (or 'Done' to stop): ")

    if item.lower() == "done":
        break

    total += float(item)

print("Total bill amount:", total)


    