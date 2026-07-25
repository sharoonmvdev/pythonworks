"""
3. Sum Until Zero
   Ask the user to enter numbers continuously. Stop when they enter 0 and print the total sum

"""
sum = 0

num = int(input("Enter a number:"))

while( num != 0):

    sum += num

    num = int(input("Enter a number:"))


print("Total sum:",sum)


