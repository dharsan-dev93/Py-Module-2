# Looping (Patterns) - Pascal's Triangle Generator in Python

## 🎯 Aim
To generate Pascal's Triangle using nested `for` loops, with the number of rows entered by the user.

## 🧠 Algorithm
1. Read the number of rows from the user.
2. Use an outer `for` loop to generate each row.
3. Start each row with `number = 1` and print spaces to align the triangle.
4. Use an inner `for` loop to print the values in that row.
5. Calculate the next value using `number = number * (i - j) // (j + 1)`.
6. Move to the next line after printing each row.

## 🧾 Program
import math

n = int(input())

for i in range(n): print(" " * (n - i - 1), end="") for j in range(i + 1): val = math.factorial(i) // (math.factorial(j) * math.factorial(i - j)) print(val, end=" ") print()
## Output
<img width="831" height="407" alt="9" src="https://github.com/user-attachments/assets/e4acc2e4-9e86-47c7-8711-b49d16a68086" />

## Result
Thus, Pascal's Triangle was successfully generated using nested loops in Python.
