
class Calculator:

    def add(self,num1,num2):

        return num1+num2
    
    def add(self,num1,num2,num3):

        return num1+num2+num3
    
    def add(self,num1,num2,num3,num4):

        return num1+num2+num3+num4
    
cal_instance = Calculator()

#cal_instance.add(100,200)

#cal_instance.add(100,200,300)

cal_instance.add(100,200,300,400)

#this not works in python- to work we have to use *args
