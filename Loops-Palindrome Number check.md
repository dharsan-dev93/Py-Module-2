# Loops in Python: Palindrome Number Checker

## 🎯 Aim
To check whether a number is a palindrome using a `while` loop.

## 🧠 Algorithm
1. Read an integer from the user and store it in `num`.
2. Copy the number into `temp` and initialize `rev` to `0`.
3. While `temp` is greater than zero, take its last digit using `% 10`.
4. Add the digit to the reversed number and remove the last digit using `// 10`.
5. Compare `rev` with `num` and display whether the number is a palindrome.

## 🧾 Program
```python
num = int(input("Enter a number: "))
temp = num
rev = 0

while temp > 0:
    digit = temp % 10
    rev = rev * 10 + digit
    temp = temp // 10

if num == rev:
    print(num, "is a palindrome number.")
else:
    print(num, "is not a palindrome number.")
```

## Output
```text
Enter a number: 121
121 is a palindrome number.
```

## Program Screenshot
![Palindrome checker program](Images/palindrome_checker_program.png)

## Output Screenshot
![Palindrome checker output](Images/palindrome_checker_output.png)

## Result
Thus, the given number was successfully checked for a palindrome using a `while` loop.
