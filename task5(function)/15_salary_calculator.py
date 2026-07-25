"""
15. Employee Salary Calculator
    Write a function to calculate employee salary including bonus and deductions.

"""

def employee_salaray(basic,bonus,deduction):

    return basic+bonus-deduction

basic = float(input("Enter basic salary:"))

bonus = float(input("Enter bonus amount:"))

deduction = float(input("Enter deduction amount:"))

print("Net salary:",employee_salaray(basic,bonus,deduction))