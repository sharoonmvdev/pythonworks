
number = int(input("Enter a number:"))

is_prime = True

for i in range(2,number):  #logic of prime number aan,1 and the same number edkanda,so athond ahn 2 and number edthe

    if number%i == 0:
        
        is_prime = False

        break #used to exit from loop

print(is_prime)


