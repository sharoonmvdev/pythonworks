"""
 Password Validation
   - Ask the user to enter a password.
   - Keep asking until the password meets the required conditions.


"""

while True:
    password = input("Enter password: ")

    upper = False
    digit = False

    for ch in password:
        
        if ch.isupper():
            upper = True

        if ch.isdigit():
            digit = True

    if len(password) >= 8 and upper and digit:
        
        print("Password accepted")
        break
    
    else:
        print("Invalid password")
        print("Password must:")
        print("1. Be at least 8 characters long")
        print("2. Contain at least one uppercase letter")
        print("3. Contain at least one digit")

    
    
    
        


