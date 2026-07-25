"""
number = ?
display PING if number? by 3
display PONG if number? by 5
display PINGPONG if number? by 15

"""

number = int(input("Enter a number:"))

if number%15 == 0:

    print("PINGPONG")

elif number%5 == 0:

    print("PONG")

elif number%3 == 0:

    print("PING")

else:

    print("invalid")


#divisible by 15 condition work avvan vedi ahn ingne order kodthe,allengil divisible by 5 mathre work avvullu