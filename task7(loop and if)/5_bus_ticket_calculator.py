"""
 Bus Ticket Fare Calculator
   - Enter passenger age.
   - Calculate fare based on age category

"""


age = int(input("Enter the age:"))

if age >= 60:
    
    fare = 50

elif age >= 18:
    
    fare = 70

else:
    
    fare = 30

print("Fare:",fare)