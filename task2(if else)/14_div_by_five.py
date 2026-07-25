"""
14. Ask the user to enter a number.
    Display "Multiple of 5" if divisible by 5, otherwise "Not a multiple of 5".

"""

number = int(input("Enter the number:"))

if number%5 == 0:

    print("Divisible by 5")

else:

    print("Not a multiple of 5")