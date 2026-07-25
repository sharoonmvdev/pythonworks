
credit_score = int(input("Enter your credit score:"))

if credit_score in range(800,850):

    print("Excellent")

elif credit_score in range(740,800):

    print("Very good")

elif credit_score in range(670,740):

    print("Good")

elif credit_score in range(580,670):

    print("Fair")

elif credit_score in range(300,580):
    print("Poor")

else:

    print("Invalid credit score")




#in is membership operator
# range nte second number nte n-1 vare ahn proceed cheyya
