"""
7. Write a program to check BMI category:
   <18.5 → Underweight
   18.5–24.9 → Normal
   25–29.9 → Overweight
   ≥30 → Obese

"""

bmi = float(input("Enter the BMI:"))

if bmi < 18.5:

    print("Underweight")

elif bmi>=18.5 and bmi<=24.9:

    print("Normal")

elif bmi>=25 and bmi<=29.9:

    print("Overweight")

else:

    print("Obese")

