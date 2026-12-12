def result(a, b):
    return a % b

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

if num2 != 0:
    print("Remainder:", result(num1, num2))
else:
    print("Modulo by zero is not allowed.")
