"""
 Student Result System
   - Enter marks for 5 subjects.
   - Calculate total and average.
   - Display grade based on average.

"""

total = 0

count = 0

while (count<5):

    mark = float(input("Enter the marks:"))

    count += 1

    total += mark

avg = total / count

print("Total marks:",total)


if avg>=80:

    print("Average mark is",avg,":A garde")

elif avg>=60:

    print("Average mark is",avg,":B garde")

elif avg>=40:

    print("Average mark is",avg,":C garde")

elif avg>=20:

    print("Average mark is",avg,":D garde")

else:

    print("Average mark is",avg,":Fail")

    















