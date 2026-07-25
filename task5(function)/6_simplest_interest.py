"""
6. Simple Interest Calculator
   Create a function to calculate simple interest using principal, rate, and time.

"""
def simp_interest(principle,rate,time):
    
    return (principle*rate*time)/100

si = simp_interest(10000,5,2)

print("Simple interest:", si)