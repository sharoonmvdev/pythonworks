"""
5. Temperature Converter
   Write a function to convert Celsius to Fahrenheit

"""
def cel_to_fahren(celsius):
    
    return (celsius * 9/5) + 32

temp = cel_to_fahren(25)

print("Fahrenheit:",temp)