
number1 = int(input("enter num1:"))

number2 = int(input("enter num2:"))

operation = input("Enter the operation(+,-,*,/,%):")

match (operation):

#f string is used to remove the overhead of commas,variables are put inside curly brackets

    case "+": print(f"{number1} + {number2} = {number1+number2}")

    case "-": print(number1,"-",number2,"=",number1-number2)

    case "*": print(f"{number1} * {number2} = {number1*number2}")
    
    case "/": print(f"{number1} / {number2} = {number1/number2}")

    case "%": print(f"{number1} % {number2} = {number1%number2}")

    case _: print("Invalid")

