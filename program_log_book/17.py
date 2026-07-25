#while or loop
#fibonacci
#is a series of numbers where each number is the sum of the two previous numbers eg:0 1 1 2 3 5 8 13...

num = int(input("Enter no.of terms:"))

a = 0
b = 1
i = 0

while(i<num):

    print(a)

    a,b = b,a+b   

    i+=1




