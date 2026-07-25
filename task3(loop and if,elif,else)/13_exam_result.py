"""
5. Write a program to check exam result:
   If any subject mark < 40 → Fail
   If all ≥ 40 and average ≥ 75 → Distinction
   If average ≥ 60 → First Class
   Else → Pass

"""

sub1 = 43

sub2 = 56

sub3 = 41

avg = (sub1+sub2+sub3) / 3

if sub1 < 40 or sub2 < 40 or sub3 < 40:

    print("Fail")

elif sub1 >= 40 and sub2 >=40 and sub3>=40 and avg>=75:

    print("Distinction")


elif avg >= 60:

    print("First Class")

else:

    print("Pass")