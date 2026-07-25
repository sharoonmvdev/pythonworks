
#read lower and upper from user
# display total from low yo upper

start = int(input("Enter start limit:"))

stop = int(input("Enter stop limit:"))

total = 0
for num in range(start,stop+1):
    
    total=total + num

print(total)