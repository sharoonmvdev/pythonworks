#if-else
#leap year

num = int(input("Enter the number:"))

if num%100 == 0 and num%400 == 0 or num%100 != 0 and num%4 == 0:

    print("The number is Leap year")

else:

    print("Not a leapyear")

