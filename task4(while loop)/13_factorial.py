"""
13. Factorial Calculator
    Ask the user for a number and calculate its factorial using a while loop.

"""

num = int(input("Enter a number:"))

fact =1

i =1

while(i<=num):
    
    fact = fact * i

    i +=1
    

print(fact)

    