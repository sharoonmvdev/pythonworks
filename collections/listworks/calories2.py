"""
calories = [1200,1500,1700,1800,1900,2100,1900,2000]

-display all consumed calories
-display calories > 1500
-display calories < 1600
-display calories in range(1500,2000)
-display total calories
-display avg calorie
-list methods

"""

calories = [1200,1500,1700,1800,1900,2100,1900,2000]

for cal in calories:
    print(cal)



print("Calories > 1500")
for cal in calories:
    if cal > 1500:
        print(cal)



print("Calories < 1600:")
for cal in calories:
    if cal <1600:
        print(cal)



print("Calories in between 1500-2000")
for cal in calories:
    if cal>=1500 and cal<=2000:
        print(cal)





print("Total calorie:")
total = 0
for cal in calories:
    total += cal

print(total)




print("Average calorie:")
entries = len(calories)

avg = total / entries

print(avg)





