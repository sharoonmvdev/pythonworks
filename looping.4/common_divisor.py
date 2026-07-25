
number = int(input("Enter a number:"))

for i in range(1,number+1):# [1,2,3,4,5,6] for number=6

    if number%i == 0: #6%1==0 T  6%2==0 T 6%3==0 T 6%4==0 F 6%5==0 F 6%6==0 T

        print(i)#1 2 3 6