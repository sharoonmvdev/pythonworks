"""
12. Login System with Attempt Limit
    User gets only 3 attempts to enter correct username and password. If failed, display "Account Locked".

"""
db_username = "luminar"

db_password = "luminar123"

count = 0

while count < 3:

    username = input("Enter the username:")

    password = input("Enter the password:")

    if username == db_username and password == db_password:

        print("Login successfully")

        break

    else:

        print("Incorrect username or password")

        count +=1

if count == 3:

    print("Account locked")

