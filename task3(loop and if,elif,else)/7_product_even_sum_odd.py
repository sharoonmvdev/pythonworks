"""
Write a program to display product of even numbers and sum of odd numbers from 10 to 20

"""
sum = 0

product =1

for num in range(10,21):

    if num%2 == 0:

        product = product * num

    else:

        sum += num

print("Product of even:",product, "\tSum of odd:",sum)



