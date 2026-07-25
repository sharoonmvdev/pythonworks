"""
11. Guess the Number Game
    System sets a number (e.g., 7). User keeps guessing until correct. Show number of attempts.

"""

number =7

count = 0

while(True):

    guess = int(input("Guess the number:"))

    count += 1

    if guess == number:

        break

print("No of attempts:",count)


