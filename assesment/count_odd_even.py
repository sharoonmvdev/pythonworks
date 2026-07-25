"""
display count of odd,even numbers from 1 to n
"""

odd_count = 0
even_count = 0


limit = int(input("Enter the limit:"))

for num in range(1,limit+1):

    if num%2 == 0:

        even_count += 1

    else:

        odd_count += 1

print("even count:",even_count)
print("odd count",odd_count)

