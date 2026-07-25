"""
1. Write a program to calculate salary with bonus:
   If salary < 20000 → 20% bonus
   20000-50000 → 10% bonus
   >50000 → 5% bonus

"""
bonus = 0

salary = int(input("Enter the salary:"))

if salary < 20000:

    bonus = salary * (20/100) 
     

elif salary <= 50000:

    bonus = salary * (10/100) 
    

else:

    bonus = salary * (5/100) 


print("Total salary:", salary + bonus)

    

