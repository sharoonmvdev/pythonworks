"""
12. Write a program to check number range:
    1–50 → "Low"
    51–100 → "Medium"
    >100 → "High"
    Otherwise → "Invalid input"

"""

num = int(input("Enter the number:"))

if  num >= 1 and num<=50:

    print("Low")

elif num >= 50 and num<=100:

    print("Medium")

elif num > 100:

    print("High")

else:

    print("Invalid input")

