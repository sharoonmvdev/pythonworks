"""
3. Even or Odd Checker
   Write a function to check whether a number is even or odd.

"""
def even_odd(num):
    
    if num%2 == 0:
        
        return "Even"
    
    else:
        
        return "Odd"
    
res = even_odd(11)

print("The number is:",res)