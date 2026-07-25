"""
6. Odd Numbers Counter
   Ask the user for a number and count how many odd numbers exist from 1 to that number

"""

num = int(input("Enter a number:"))

i =1

count = 0

while(i<=num):
    
    if i%2 != 0:
        
        count += 1

    i += 1

print("Total odd number count:",count)
        

    
    