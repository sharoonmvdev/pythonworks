"""
 Voting Eligibility System
    - Check eligibility for multiple users using a loop.
    - Display whether each user can vote.

"""

count = int(input("Enter the number of users: "))

for i in range(count):
    
    age = int(input(f"Enter age of user {i+1}: "))

    if age >= 18:

        print("Eligible to vote")

    else:
        print("Not eligible to vote")







