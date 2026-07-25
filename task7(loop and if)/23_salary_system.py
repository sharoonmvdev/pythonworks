"""
Salary Processing System
    - Enter employee salary details.
    - Calculate bonus and deductions.

"""

salary = float(input("Enter the salary:"))

bonus = salary * 0.10    

deduction = salary * 0.05  

net_salary = salary + bonus - deduction

print("Salary:", salary)

print("Bonus:", bonus)

print("Deduction:", deduction)

print("Net Salary:", net_salary)