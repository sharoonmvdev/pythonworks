"""
 Online Shopping Discount
   - Enter purchase amount.
   - Apply discount based on purchase value.
   - Display final amount.

"""
discount = 0

amount = int(input("Enter the purchase amount:"))

if amount>1000:
    
    discount = 10

    print("Discount rate = %",discount)

    print("Final amount = ",amount - amount * (10/100))

elif amount >500:
    
    discount = 5

    print("Discount rate = %",discount)

    print("Final amount = ",amount - amount * (5/100))


else:
    
    print("No discount")

    print("Final amount =",amount)
          


    


    
    
    

