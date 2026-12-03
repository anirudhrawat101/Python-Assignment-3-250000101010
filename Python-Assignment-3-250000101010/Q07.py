# Write a program to count the number of digits, alphabets and special characters in a string.

s = input("Enter a string: ")
digits = alphabets = special = 0
for ch in s:
    if ch.isdigit():
        digits += 1
    elif ch.isalpha():
        alphabets += 1
    else:
        special += 1
print("Digits             =", digits)
print("Alphabets          =", alphabets)
print("Special characters =", special, "(spaces included)")
