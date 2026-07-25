"""
11. Password Validator
    Write a function to validate password rules such as minimum length and numbers.

"""
def val_password(password):

    if len(password)>=8:

        for ch in password:

            if ch.isdigit():

                print("Valid password")

                return

    print("Invalid password")

password = input("Enter the password:")

val_password(password)

        


   


