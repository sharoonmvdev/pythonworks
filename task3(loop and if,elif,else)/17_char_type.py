"""
9. Write a program to check character type:
   Alphabet → check uppercase or lowercase
   Digit → print "Number"
   Special character → print "Special Character"

"""

ch = input("Enter the character:")

if ch.isalpha():

    if ch.isupper():

        print("Uppercase Alphabet")

    else:

        print("Lowercase Alphabet")

elif ch.isdigit():

    print("Number")

else:

    print("Special Character")


