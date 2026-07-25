"""
Ask the user to enter a password
Display "Valid password" if its length is atleast 8 characters, otherwise "Too short"

"""

password = input("Enter password:")

if len(password) < 8:

    print("Too short")

else:

    print("Valid password")