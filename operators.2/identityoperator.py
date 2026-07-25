"""
identity operator[is]: check two objects are pointing to same memory location or not

"""

aswin_age = 20

anal_age = 20

#here two variables are pointed to same memory location

print(aswin_age is anal_age) #so the output should be true



aswin_fvrt_food = ["biriyani","friedrice"]

anal_fvrt_food =  ["biriyani","friedrice"]

print(aswin_fvrt_food is aswin_fvrt_food)




person_from_thrissur = ["hari"]

person_from_kakkanad = ["hari"]

print(person_from_thrissur is person_from_kakkanad)



person_from_thrissur = "hari"

person_from_kakkanad = "hari"

print(person_from_thrissur is person_from_kakkanad)