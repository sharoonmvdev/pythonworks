"""
9. Student Marks Entry
   Keep asking marks for students. Stop when user enters -1. Display total students and average marks.

"""

total = 0

count = 0

while True:
    
    marks = int(input("Enter the marks(-1 to stop):"))
    
    if marks == -1:
        
        break
    
    total += marks

    count += 1

if count >0:
    
    avg = total / count

    print("Total students:",count)

    print("Average marks:",avg)

else:
    
    print("No mark entered")
        
    
   
    

    
