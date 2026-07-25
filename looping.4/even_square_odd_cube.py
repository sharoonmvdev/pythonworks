
"""
w.a.p to display sum of square of even and sum of cube of odd
"""
#1,2,3,4,5,6
#1^3 + 3^3 + 5^3
#2^2 + 4^2 + 6^2


even_total = 0
odd_total = 0

for num in range(5,12):

    if num%2 == 0:

        square = num ** 2
        even_total = even_total + square
    
    else:

        cube = num ** 3
        odd_total = odd_total + cube

print("sum of square of even:",even_total)

print("sum of cube of odd:",odd_total)


