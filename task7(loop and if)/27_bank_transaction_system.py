"""
Bank Transaction System
    - Deposit money.
    - Withdraw money.
    - Check balance using a menu-driven loop

"""

print("Bank Transaction System:")
print("1. Deposit")
print("2. Withdraw")
print("3. Check Balance")
print("4. Exit")

balance = 1000

while True:

    choice = int(input("Enter your choice: "))

    if choice == 1:

        amount = float(input("Enter deposit amount: "))

        balance += amount

        print("Amount Deposited")

    elif choice == 2:

        amount = float(input("Enter withdrawal amount: "))

        if amount <= balance:

            balance -= amount

            print("Amount Withdrawn")

        else:

            print("Insufficient Balance")

    elif choice == 3:

        print("Current Balance:", balance)

    elif choice == 4:

        print("Transcation completed")

        break

    else:

        print("Invalid Choice")





    