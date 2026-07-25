"""
Employee Attendance Tracker
   - Enter attendance status for 30 days.
   - Count total present and absent days.

"""
present = 0
absent = 0
day = 1

while day <= 30:
    status = input("Enter attendance (P/A): ")

    if status == "P":
        present += 1

    elif status == "A":
        absent += 1

    day += 1

print("Present Days =", present)
print("Absent Days =", absent)
    


   
        




    
