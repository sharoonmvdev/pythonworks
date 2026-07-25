"""
anonymous function with single expression

"""

add = lambda num1,num2 : num1+num2

print(add(100,200))


cube = lambda n:n**3

print(cube(3))


sub = lambda num1,num2 : num1-num2

print(sub(200,20))


odd_or_even = lambda num: "even" if num%2 == 0 else "odd"

print(odd_or_even(5))



#write a lambda function to square the number

square = lambda num:num**2

print(square(4))


#return the largest of two numbers

max_two = lambda num1,num2: num1 if num1>num2 else num2

print(max_two(100,390))


#min_two

min_two = lambda num1,num2: num1 if num1<num2 else num2

print(min_two(50,70))


