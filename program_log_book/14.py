#while loop
# number palindrome
# palindrome is a number or string that reads the same forwards and backwards eg:121,1331,madam

num = int(input("Enter the number:"))

number_copy = num

reverse = 0

while(num > 0):

    digit = num% 10

    reverse = (reverse * 10) + digit 

    num = num //10

if reverse == number_copy:

    print(reverse,"is Palindrome")

else:

    print(reverse,"is not a Palindrome")


    
