"""
11. Ask the user to enter a year.
    Display "Leap year" if divisible by 4, otherwise "Not a leap year".

"""

year = int(input("Enter a year:"))

if year%100 == 0 and year%400 ==0 or year%100 != 0 and year%4 == 0:

    print("Leap year")

else:

    print("Not a leap year")

    