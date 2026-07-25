
"""for finding factorial of number =5

 do 1*2*3*4
"""


fact = 1    #product nn pakaram ivde factorial aaki

number = int(input("Enter the number:"))

for num in range(1,number+1):

    fact = fact * num

print("factorial is:",fact)
