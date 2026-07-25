"""
 Exam Pass Counter
    - Enter marks for 20 students.
    - Count pass and fail students.

"""
passed = 0
failed = 0
count = 0

while(count<20):

    mark = int(input("Enter the mark of student:"))

    count += 1

    if mark >= 40:

        passed +=1

    else:

        failed += 1

print("Count of passed students:",passed)
print("Count of failed students:",failed)


