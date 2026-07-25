"""
9. Replace Negative Numbers
Replace negative numbers with 0 using list comprehension.

nums = [5, -2, 7, -8, 10, -1]


"""

nums = [5, -2, 7, -8, 10, -1]

replace_neg = [num if num >=0 else 0     for num in nums ]

print(replace_neg)