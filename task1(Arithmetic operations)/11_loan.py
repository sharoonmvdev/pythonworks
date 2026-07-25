"""
Loan Calculation (Basic EMI Approximation)*
Loan amount = ₹50,000
Interest rate = 10% per year
Time = 2 years

Task:

* Calculate total interest
* Calculate total amount to be paid
* Calculate approximate monthly payment

"""

loan_amount = 50000

intrst_rate = 10

years = 2

total_interest = (loan_amount * intrst_rate * years) / 100

total_amount = loan_amount + total_interest

monthly_payment = total_amount / (years * 12)

print("Total interest:",total_interest)

print("Total amount to be paid:",total_amount)

print("Monthly payment:",monthly_payment )
