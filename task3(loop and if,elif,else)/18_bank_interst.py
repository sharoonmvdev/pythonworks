"""
10. Write a program to calculate bank interest:
    Age < 18 → 4%
    18–60 → 6%
    >60 → 8%

"""

age = int(input("Enter the age:"))

amount = int(input("Enter the deposit amount:"))

if age < 18:

    rate = 4

elif  age<=60:

    rate = 6 

else:

    rate = 8

intrest = (amount*rate)/100

print("Interest Rate:", rate, "%")
print("Interest :", intrest)
