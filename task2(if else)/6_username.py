"""
6. Store a correct username "admin".
   Ask user to enter username and check if it matches.
   Display "Welcome" or "Invalid user".

"""

db_username = "admin"

username = input("Enter a username:")

if db_username == username:

    print("Welcome")

else:

    print("Invalid user")

