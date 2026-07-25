
import random

db_number = random.randint(1,10)

attempt_count = 0

while(True):

    if attempt_count == 3:

        print("failed to guess the number")

        break

    attempt_count = attempt_count + 1

    input_number = int(input("Enter a number:"))

    if db_number == input_number:

        print("Match found")

        break

    print("Try again")