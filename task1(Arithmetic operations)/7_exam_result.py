"""
 Exam Result Processing*
A student scored marks:

* Math = 78
* Science = 82
* English = 69
* Computer = 90

Task:

* Calculate total marks
* Calculate average
* Calculate percentage

"""

maths = 78

science = 82

english = 69

computer = 90

total_sub = 4

total_mark = maths + science + english + computer

print("Total Marks:",total_mark)

print("Average Mark",total_mark / total_sub)

#let total mark for each four subject is 400
print("Percentage:",(total_mark / 400) * 100)