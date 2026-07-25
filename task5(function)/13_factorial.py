"""
13. Factorial Using Function
    Write a function to calculate factorial of a number.

"""
def fact(number):

    fact =1

    for i in range (1,number+1):

        fact = fact * i

    return fact

number = int(input("Enter the number:"))

print("Factorial of the num:",fact(number))



   