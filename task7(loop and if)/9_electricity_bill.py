"""
 Electricity Bill Calculator
   - Enter electricity units consumed.
   - Calculate bill based on slab rates.

"""

units = int(input("Enter the units comsumed:"))

bill = 0

if units <= 100:
    
    bill = units * 5

elif units <= 200:
    
    
    bill = (100 * 5) + (units - 100)*7

else:
    
    bill = (100 * 5) + (100*7) + (units - 200)*10

print("Total bill:",bill)






