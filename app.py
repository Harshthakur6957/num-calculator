# app.py
print("--- Calculator Program ---")
try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    
    print(f"Result of Addition: {num1} + {num2} = {num1 + num2}")
    print(f"Result of Multiplication: {num1} * {num2} = {num1 * num2}")
except ValueError:
    print("Please enter valid numbers.")