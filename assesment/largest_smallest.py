
number = int(input("Enter a number:"))

largest = 0

smallest = number % 10

while(number != 0):

    digit = number % 10

    if digit > largest:

        largest = digit

    if digit < smallest:

        smallest = digit

    number = number // 10

print("Larest:",largest)
print("Smallest:",smallest)



