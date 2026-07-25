"""
Classroom Attendance Percentage
A student attended 42 classes out of 50 total classes.

Task:

* Calculate attendance percentage
* Check if the student is eligible (minimum required = 75%)

"""

total_classes = 50

attended_classes = 42

atten_percent = (attended_classes / total_classes) * 100

print("Attendence percentage:",atten_percent)

if atten_percent > 75:

    print("Student is eligible")

else:

    print("Student is not eligible")
