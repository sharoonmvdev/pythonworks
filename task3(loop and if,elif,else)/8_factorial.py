"""
Factorial of a number

"""

fact = 1

number = int(input("Enter a number:"))

for num in range(1,number+1):

    fact = fact * num

print(fact)