"""
8. ATM Withdrawal System
   User has a balance of 10000. Allow withdrawals until balance becomes zero or user exits. 
   Display remaining balance after each transaction.

"""

balance = 10000

while(balance > 0):

    amount = int(input("Enter the amount to be withdraw:"))

    if amount > balance:
        
        print("Insufficient Balance")

    else:
        
        balance = balance - amount

        print("Remaining balance:",balance)

    choice = input("Want to continue?(yes/no):")

    if choice == "no":
        
        break
    
print("Transcation ended")



    
