import math

operator1 = (input("Select operator(+, -, *, /):"))

if operator1 not in {"+","-","*","/"}:
    print("Invalid operator! Please choose from +, -, *, /")

operator2 = (input("Select operator(+, -, *, /):"))

num1 = float(input("Input first number:"))
num2 = float(input("Input second number:"))

if num2 == 0:
    print("Error: Division by zero is not allowed")