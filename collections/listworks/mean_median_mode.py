
numbers = [10,11,12,7,8,9,10,11,15]

#mean
total = 0 

for num in numbers:

    total += num

mean = total / len(numbers)

print("Mean:",mean)



#median

numbers.sort()

print(numbers)

length = len(numbers)-1     #to adjust with index use -1

mid = length // 2

print("Median:",numbers[mid])





#mode

max_frequent_count = numbers.count(numbers[0])
 
max_frequent_number = numbers[0]      #assume cheyyan

for num in numbers:

    if numbers.count(num) > max_frequent_count:

        max_frequent_count = numbers.count(num)

        max_frequent_number = num

print("MODE:",max_frequent_number)

 