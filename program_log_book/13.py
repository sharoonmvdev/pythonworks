#while loop
# armstrong number
# armstrong number of three digit is a number such that the sum of cubes of its digit is equal to the number itself

num = int(input("Enter a number:"))

number_copy = num

sum = 0

while(num > 0):

    digit = num % 10

    sum = sum + digit ** 3
    
    num = num//10

if sum == number_copy:

    print(sum,"is Amstrong Number")

else:

    print(sum,"Not a Armstrong number")
