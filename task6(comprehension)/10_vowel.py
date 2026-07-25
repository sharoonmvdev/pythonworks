"""
10. Vowel Filter
Using list comprehension, extract only vowels from a string.

text = "luminar technolab"

"""

text = "luminar technolab"

vowels = "aeiou"

vowels_check = [ch   for ch in text   if ch in vowels]

print(vowels_check)

