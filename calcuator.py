a = float(input("Enter the 1st number - "))
b = float(input("Enter the 2nd number - "))
op = input("Enter the operator ( +, - , * , / , % , **):")

if op == "+":
    print(a+b)
elif op == "-":
    print(a-b)
elif op == "*":
    print(a*b)
elif op == "/":
    print(a/b)
elif op == "**":
    print(a**b)
elif op == "%":
    print(a%b)
else:
    print("Invalid operation")