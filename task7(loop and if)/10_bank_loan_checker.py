"""
 Bank Loan Eligibility Checker
    - Enter age and monthly salary.
    - Check whether the customer is eligible for a loan.

"""

age = int(input("Enter the age:"))

salary = float(input("Enter the salary amount:"))

if age >=18 and salary >= 10000:

    print("Customer is eligible for loan")

else:

     print("Customer is not eligible for loan")

