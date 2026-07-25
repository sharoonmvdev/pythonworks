#*args (accpet any number of parameter as tuples)
#**kwargs [key word arguments]

def display_employee(**kwargs):

    print(kwargs)

display_employee(id =12,name ="hari",dep ="developer",n_place ="kakkanad",job_location="thrissur")



def display_student_details(**kwargs):

    print(kwargs["name"])
    print(kwargs["course"])

display_student_details(roll=123,name="shaa",course="django")

