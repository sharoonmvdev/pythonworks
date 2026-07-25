
spending_score = int(input("Enter the spending score :"))

#100-80

if spending_score <= 100 and spending_score > 80:

    print("Champions")

#80-60

elif spending_score <=80 and spending_score >60:

    print("High potetntial")

elif spending_score <=60 and spending_score > 40:

    print("Moderate")


elif spending_score <= 40 and spending_score > 20:

    print("Low spenders")

elif spending_score <= 20 and spending_score >1:

    print("Inactive customers")

else:

    print("Invalid")
