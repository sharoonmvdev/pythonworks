"""
 Mobile Recharge System
    - Display recharge plans.
    - Accept user selection and show recharge details.

"""

print("Mobile Recharge Plans:")
print("1. 199 pack")
print("2. 299 pack")
print("3. 399 pack")


choice = int(input("Select a recharge plan (1-3): "))

if choice == 1:

    print("Amount: 199")
    print("Validity: 28 Days")
    print("Data: 1.5GB/day")

elif choice == 2:
   
    print("Amount: 299")
    print("Validity: 28 Days")
    print("Data: 2GB/day")

elif choice == 3:
    
    print("Amount: ₹599")
    print("Validity: 28 Days")
    print("Data: 2GB/day")


else:
    print("Invalid Plan Selection")