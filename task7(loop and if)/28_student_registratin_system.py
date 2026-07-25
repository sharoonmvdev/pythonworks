"""
 Student Registration System
    - Register students until the user stops.
    - Display total registered students.


"""
count = 0

while True:

    name = input("Enter student name (or 'stop' to finish): ")

    if name.lower() == "stop":

        break

    count += 1

    print("Student Registered")

print("Total Registered Students:", count)











    