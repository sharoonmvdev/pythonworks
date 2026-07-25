"""
7. Multiplication Table Function
   Write a function that prints the multiplication table of a given number

"""

def multi(num):
    
    for i in range(1,num+1):
        
        print(num,"*",i,"=",num * i)

print(multi(8))