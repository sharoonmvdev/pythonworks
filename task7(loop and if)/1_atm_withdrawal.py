"""
 ATM Withdrawal System
   - Enter account balance and withdrawal amount.
   - Check if sufficient balance is available.
   - Display updated balance or insufficient balance message.

"""

balance = int(input("Enter the account balance:"))

withdraw_amt = int(input("Enter the withdrawal amount:"))

if balance > withdraw_amt:

    balance = balance - withdraw_amt

    print("Remaining Balance:",balance)

else:

    print("Insufficient balance")

    