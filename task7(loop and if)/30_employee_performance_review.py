"""
 Employee Performance Review
    - Enter employee ratings.
    - Categorize as Excellent, Good, Average, or Poor.

"""
rating = int(input("Enter employee rating (1-10): "))

if rating >= 9:

    print("Performance: Excellent")

elif rating >= 7:

    print("Performance: Good")

elif rating >= 5:

    print("Performance: Average")

else:
    
    print("Performance: Poor")
