# display the largest digit in a number
# number = 175 => 7
# number = 169 => 9

number = 193

largest = 0

while(number != 0):

    digit = number % 10

    if digit>largest:

        largest = digit

    number = number // 10

print(largest)

