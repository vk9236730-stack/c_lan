print(".....Calculator......")

a = int(input("Enter first number: "))
op = input("Enter operator (+, -, *, /): ")
b = int(input("Enter second number: "))

if op == "+":
    c = a + b
    print("Result: ", c)
elif op == "-":
    c = a - b
    print("Result: ", c)
elif op == "*":
    c = a * b
    print("Result: ", c)
elif op == "/":
    c = a / b
    print("Result: ", c)
else:
    print("Invalid operator")
