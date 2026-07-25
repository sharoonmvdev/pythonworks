
expense = [870,670,780,1200,1300,1400,870]

#find total
total = 0

for amount in expense:
    total += amount

print(total)



#find average
avg = total / len(expense)

print("AVG:",avg)



#find expense > avg.expense
for amount in expense:

    if amount > avg:

        print(amount)

        


#max,min

maximum = expense[0]

for amount in expense:
    if amount>maximum:
        maximum=amount

print("MAX:",maximum)



minimum = expense[0]

for amount in expense:
    if amount<minimum:
        minimum=amount

print("MIN:",minimum)

