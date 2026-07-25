#easy way to create a new list|tuple|set|dictionary from sequence is comprehension

#syntax:
# result = [ return_value  iteration  condition ]

numbers = [2,3,4,5,6]

squares = [ num ** 2  for num in numbers]

print(squares)

cube = [num**3  for num in numbers]

print(cube)