
# 1634

# 1^4 + 6^4 + 3^4 + 4^4

number = int(input("Enter the number:"))

number_copy = number

digit_count = 0

while(number != 0):

    digit = number % 10

    digit_count += 1

    number = number // 10
    
total = 0

while(number_copy != 0):

    digit = number_copy % 10

    exponent = digit ** digit_count

    total = total + exponent

    number_copy = number_copy // 10

print(total)

