"""
8. Student Grade Calculator
   Create a function that accepts marks and returns grade based on conditions.

"""
def grade(marks):

   if marks>80:

      return "A"

   elif marks>60:

      return "B"

   elif marks>40:

      return "C"

   elif marks>=20:

      return "D"

   else:

      return "Fail"
   

print("Grade:",grade(20))
