"""
Attendance Percentage Calculator
    - Enter total classes and attended classes.
    - Calculate percentage and exam eligibility.

"""

total_class = int(input("Enter the total classes:"))

attended_class = int(input("Enter the attended classes:"))

percentage = (attended_class/total_class)*100

print("Total percentage of class attended:%",percentage)

if percentage >=60:

    print("Student is eligible for exam")

else:

    print("Student is not eligible for exam")