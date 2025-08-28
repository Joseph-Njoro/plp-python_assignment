# Basic Calculator Program

# Ask for user input
num1 = input("Enter the first number: ")
num2 = input("Enter the second number: ")
operation = input("Enter an operation (+, -, *, /): ")

# Convert inputs to float if valid
try:
    num1 = float(num1)
    num2 = float(num2)
except ValueError:
    print("Invalid number input! Please enter numeric values.")
    exit()

# Perform calculation
if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        print("Error: Division by zero is not allowed.")
        exit()
else:
    print("Invalid operation! Choose +, -, *, or /.")
    exit()

# Display result
print(f"{num1} {operation} {num2} = {result}")
