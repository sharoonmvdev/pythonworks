"""
14. Fibonacci Series Function
    Create a function to generate Fibonacci series up to n terms.

"""

def fibonacci(n):

    a =0
    b= 1

    for i in range(n):

        print(a)

        a,b = b, a + b

n = int(input("Enter the number of terms:"))

fibonacci(n)






