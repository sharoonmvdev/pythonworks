"""
syntax:

if condition1:
   stmt1

elif condition2:
   stmt2

elif condition3:
   stmt3
.
.
.

else:

"""

number = int(input("Enter a number:"))

if number>0:

    print("Number is +ve")

elif number<0:

    print("Number is -ve")

elif number == 0:

    print("Number is zero")

else:

    print("Invalid number")