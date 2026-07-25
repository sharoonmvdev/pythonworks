
char = input("Enter character:")

if char.isalpha():

    print("ALPHABET")


elif char.isdigit():

    print("NUMBER")


elif not char.isalnum():

    print("Special Character")


