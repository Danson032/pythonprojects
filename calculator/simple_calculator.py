# this is a simple calculator app
"""
Ask the user to enter first number
Ask the user to enter the operator
Ask the user to enter the second numeber
"""


Num1 =int(input("Enter the 1st number: "))
operator = input("Enter the operator ( + , - , * , / ): ")
Num2 =int(input("Enter the 2nd number: "))

if operator == "+":
    result=Num1 + Num2
    print(result)
elif operator == "-":
    result=Num1 - Num2
    print(result) 
elif operator == "*":
    result=Num1 * Num2
    print(result)
elif operator == "/":
    result=Num1 / Num2
    print(result)