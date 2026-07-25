"""
1. Password Retry System
   Ask the user to enter a password. Keep asking until they enter the correct password "python123"

"""

password = input("Enter the password:")

db_password = "python123"

while(password != db_password):

    password = input("Enter the correct password:")        

print("Access granted")

    

   



