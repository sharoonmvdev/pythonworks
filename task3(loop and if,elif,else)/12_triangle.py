"""
4. Write a program to classify a triangle based on sides:
   All equal → Equilateral
   Two equal → Isosceles
   All different → Scalene


"""

side1 = 2

side2 = 3

side3 =5

if side1==side2==side3:

    print("Equilateral")

elif side1 == side2 or side1 == side3 or side2==side3:

    print("Isosceles")

else:

    print("Scalene")