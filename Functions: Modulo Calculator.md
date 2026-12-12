# Functions in Python: Modulo Calculator

## 🎯 Aim
To define a Python function that accepts two integers and returns their remainder using the modulo (`%`) operator.

## 🧠 Algorithm
1. Define a function named `result` with two parameters, `a` and `b`.
2. Return `a % b` from the function.
3. Read two integer values from the user.
4. Check that the second number is not zero.
5. Call the function and display the remainder. If the second number is zero, display an error message.

## 🧾 Program
```python
def result(a, b):
    return a % b

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

if num2 != 0:
    print("Remainder:", result(num1, num2))
else:
    print("Modulo by zero is not allowed.")
```

## Output
```text
Enter the first number: 21
Enter the second number: 5
Remainder: 1
```

## Program Screenshot
![Modulo calculator program](Images/modulo_calculator_program.png)

## Output Screenshot
![Modulo calculator output](Images/modulo_calculator_output.png)

## Result
Thus, the modulo calculator was successfully implemented using a user-defined Python function.
