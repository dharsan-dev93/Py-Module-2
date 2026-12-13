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
num = int(input()) temp = num rev = 0

while temp > 0: rev = (10 * rev) + temp % 10 temp = temp // 10

if rev == num: print("Palindrome") else: print("Not a palindrome")
## Output
<img width="468" height="357" alt="10" src="https://github.com/user-attachments/assets/e0a8c20a-55a9-4c2d-9c21-921dd6d24e58" />

## Result
Thus, the given number was successfully checked for a palindrome using a `while` loop.
