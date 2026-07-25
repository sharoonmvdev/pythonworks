"""
 Login System
    - Allow only 3 login attempts.
    - Lock account after three failed attempts.

"""
username = "abhi"
password = "abhi123"

attempt = 0

while(attempt < 3):

    user = input("Enter the username:")
    pwd = input("Enter the password:")

    if user == username and pwd == password:

        print("Login succesfully")

    else:

        attempt +=1

        print("Invalid username or password")

if attempt == 3:

    print("Account locked")

