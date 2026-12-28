c = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /): ")
b = float(input("Enter second number: "))
if operator == "+":
    print("Result:", c + b)
elif operator == "-":
    print("Result:", c - b)
elif operator == "*":
    print("Result:", c * b)
elif operator == "/":
    if b != 0:
        print("Result:", c / b)
    else:
        print("Cannot divide by zero.")
else:
    print("Invalid operator.")
