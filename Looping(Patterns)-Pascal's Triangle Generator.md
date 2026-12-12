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
```python
rows = int(input("Enter the number of rows: "))

for i in range(rows):
    number = 1
    print(" " * (rows - i), end="")
    for j in range(i + 1):
        print(number, end="   ")
        number = number * (i - j) // (j + 1)
    print()
```

## Output
```text
Enter the number of rows: 5
     1
    1 1
   1 2 1
  1 3 3 1
 1 4 6 4 1
```

## Program Screenshot
![Pascal's triangle program](Images/pascals_triangle_program.png)

## Output Screenshot
![Pascal's triangle output](Images/pascals_triangle_output.png)

## Result
Thus, Pascal's Triangle was successfully generated using nested loops in Python.
