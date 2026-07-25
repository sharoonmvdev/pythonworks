"""
2. Write a program to check login:
   If username and password match → "Login Successful"
   If username correct but password wrong → "Incorrect Password"
   Else → "User not found"

"""
db_username = "luminar"

db_password = "luminar123"

user_name = input("Enter the username:")

password = input("Enter the password:")

if user_name == db_username and db_password == password:

    print("Login Successfully")

elif user_name == db_username and db_password != password:

    print("Incorrect password")

else:

    print("User not found")

