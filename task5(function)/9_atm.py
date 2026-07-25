"""
9. ATM Balance Checker
   Write functions for deposit, withdrawal, and balance checking in an ATM system

"""
balance = 10000

def deposit(amount):
    global balance
    balance = balance + amount

def withdrawal(amount):
    
    global balance
    
    if amount <= balance:
            
       balance = balance - amount

    else:
        
        print("Insufficient Balance")

def check_balance():
    
    print("Balance =",balance)


deposit(500)

withdrawal(300)

check_balance()
    


