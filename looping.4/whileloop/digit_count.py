
number = 45678

count = 0 

while(number != 0):

    digit = number % 10

    count = count + 1

    number = number // 10

print(count)

