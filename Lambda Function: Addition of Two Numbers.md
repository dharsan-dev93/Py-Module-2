# Lambda Function in Python: Addition of Two Numbers

## 🎯 Aim
To create a lambda function that accepts two numbers and returns their sum.

## 🧠 Algorithm
1. Read two integer values from the user.
2. Create a lambda function that accepts `a` and `b` and returns `a + b`.
3. Call the lambda function with the two input values.
4. Display the sum.

## 🧾 Program
```python
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

add = lambda a, b: a + b

print("Sum:", add(num1, num2))
```

## Output
```text
Enter the first number: 12
Enter the second number: 8
Sum: 20
```

## Program Screenshot
![Lambda addition program](Images/lambda_addition_program.png)

## Output Screenshot
![Lambda addition output](Images/lambda_addition_output.png)

## Result
Thus, two numbers were successfully added using a Python lambda function.
