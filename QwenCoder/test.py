# Function to perform addition
def add(num1, num2):
    return num1 + num2

# Function to perform subtraction
def subtract(num1, num2):
    return num1 - num2

# Function to perform multiplication
def multiply(num1, num2):
    return num1 * num2

# Function to perform division
def divide(num1, num2):
    if num2 == 0:
        return "Error! Division by zero."
    return num1 / num2

# Function to perform modulus operation
def modulus(num1, num2):
    return num1 % num2

# Function to perform exponentiation
def exponentiate(num1, num2):
    return num1 ** num2

# Function to perform floor division
def floor_divide(num1, num2):
    if num2 == 0:
        return "Error! Division by zero."
    return num1 // num2

# Taking input from the user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operation = input("Enter operation (add, subtract, multiply, divide, modulus, exponentiate, floor_divide): ")

# Performing the selected operation and printing the result
if operation == "add":
    print(f"The sum of {num1} and {num2} is: {add(num1, num2)}")
elif operation == "subtract":
    print(f"The difference between {num1} and {num2} is: {subtract(num1, num2)}")
elif operation == "multiply":
    print(f"The product of {num1} and {num2} is: {multiply(num1, num2)}")
elif operation == "divide":
    result = divide(num1, num2)
    if isinstance(result, str):
        print(result)
    else:
        print(f"The quotient of {num1} divided by {num2} is: {result}")
elif operation == "modulus":
    print(f"The remainder when {num1} is divided by {num2} is: {modulus(num1, num2)}")
elif operation == "exponentiate":
    print(f"{num1} raised to the power of {num2} is: {exponentiate(num1, num2)}")
elif operation == "floor_divide":
    result = floor_divide(num1, num2)
    if isinstance(result, str):
        print(result)
    else:
        print(f"The floor division of {num1} by {num2} is: {result}")
else:
    print("Invalid operation. Please choose one of the following: add, subtract, multiply, divide, modulus, exponentiate, floor_divide")