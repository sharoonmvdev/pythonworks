"""
user has a balance of 10000. allow withdrawals until balance becomes zero or  user exits. display remainning balance

"""

balance = 10000

while(True):

    amount = int(input("Enter the amount you wanted to withdraw:"))

    if amount>balance:

        print("Insufficient Balance")

        break

    balance = balance - amount

    print("your available balance is:",balance)